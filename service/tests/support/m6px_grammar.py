"""M6-PX r9 condition-2 classifier prototype (S13; S12 independent review finding S12-M6-01).
r9 over r8: (1) one depth-aware block-comment scanner (`_skip_comment`, PostgreSQL nests /* */) is shared by the
main lexer and the whitespace/comment skip before a UESCAPE clause, so a nested comment between a U& token and
UESCAPE no longer hides the clause; an unterminated nested comment fails closed (`cond2:lex`). (2) The F1 `%I`
marker keeps identifier adjacency: the placeholder is substituted without padding, so `%I_xml(`, `query_to_%I(`,
`"%I_xml"(` lex to ONE identifier containing the marker; any identifier or quoted identifier containing the marker
in call position (followed by `(`, after comments) fails closed (`cond2:identifier-constructed call in dynamic
form`). All 58 r8 fixtures and the pin-mutation control are kept unchanged.
Basis: M6-PX r8 condition-2 classifier prototype (S12; S11 independent delta review finding S11-M6-01).
r8 over r7: the lexer recognises PostgreSQL Unicode-escape tokens U&"..." (identifier) and U&'...' (string), with an
optional UESCAPE clause, and normalises them to the identifier / string they denote (4- and 6-digit escapes, surrogate
pairs, doubled escape character); a malformed escape, an invalid UESCAPE character or code point 0 fails closed
(`cond2:lex`). An F1 literal is checked for SQL-executing builtins after substitution (plain, quoted or U& written:
`cond2:SQL-executing builtin in dynamic form`), and an F1 `%I` placeholder in call position (`%I(`), which could
construct a builtin name from a value, fails closed (`cond2:identifier-constructed call in dynamic form`); no current
migration has one. All 39 r7 fixtures and the pin-mutation control are kept unchanged.
Basis: M6-PX r7 condition-2 classifier (S11; S10 consolidated independent review finding S10-M6-01).
r7 over r6: every statement inside a routine or DO body is classified (bounded plpgsql/sql statement grammar);
a nested direct GRANT/REVOKE is shaped exactly like a top-level one (so a GRANT naming dpt_guard fails); an
unknown body statement fails closed; SQL-executing builtins are matched also as quoted identifiers.
Basis: M6-PX r6 condition-2 classifier (S10; Codex S10 M6-PX reviews R4-03, round-2 R2-01/R2-02/R2-04).
Author-run, non-effective evidence. r6 over r5: F1 must consume the balanced format() call and end at `;`, INTO, USING
or the end of the body; format specifiers are parsed exactly (PostgreSQL %[n$][-][width]{s,I,L} and %%); every `%s`
site must be pinned (file statement, statement-token hash, literal hash, argument hash, reason) or it fails closed;
fixtures compare exact diagnostic sets.

Implements the bounded grammar written into M6-PX r5 §2.5 and fails closed: every top-level statement must match a
listed class, every routine or DO body must be dollar-quoted plpgsql/sql, every dynamic-SQL site must be form F1
(`EXECUTE format('<one literal>', ...)` followed by `;`, INTO, USING or the end), and every format() call elsewhere is F2.

    python -I m6px_r8_grammar.py <migrations dir> <out json>      # scans 001..009, the fixtures, the pin-mutation control
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys

# ---------------------------------------------------------------- lexer (PostgreSQL lexical rules, subset needed)
DOLLAR = re.compile(r"\$([A-Za-z_][A-Za-z_0-9]*)?\$")
IDENT = re.compile(r"[A-Za-z_\x80-￿][A-Za-z_0-9$\x80-￿]*")


class LexError(Exception):
    pass


HEX = set("0123456789abcdefABCDEF")


def _skip_comment(src: str, i: int) -> int:
    """r9 (S12-M6-01): end index of the block comment opening at src[i] ('/*'). PostgreSQL block comments nest; the
    depth is counted and an unterminated (possibly nested) comment fails closed. The ONLY block-comment scanner:
    the main lexer and the UESCAPE look-ahead both use it."""
    n, depth, i = len(src), 1, i + 2
    while depth:
        if i >= n:
            raise LexError("unterminated comment")
        if src.startswith("/*", i):
            depth, i = depth + 1, i + 2
        elif src.startswith("*/", i):
            depth, i = depth - 1, i + 2
        else:
            i += 1
    return i


def _skip_blank(src: str, i: int) -> int:
    """Index of the next character that is not whitespace or a comment (UESCAPE may follow after either).
    r9 (S12-M6-01): block comments are skipped depth-aware through _skip_comment (r8 stopped at the first '*/')."""
    n = len(src)
    while i < n:
        if src[i].isspace():
            i += 1
        elif src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j + 1
        elif src.startswith("/*", i):
            i = _skip_comment(src, i)
        else:
            break
    return i


def _quoted(src: str, i: int, q: str):
    """Body of a quoted token starting at the opening quote src[i] (doubled quotes un-doubled) and the end index."""
    j, buf, n = i + 1, [], len(src)
    while True:
        k = src.find(q, j)
        if k < 0:
            raise LexError("unterminated identifier" if q == '"' else "unterminated string")
        buf.append(src[j:k])
        if k + 1 < n and src[k + 1] == q:
            buf.append(q)
            j = k + 2
            continue
        return "".join(buf), k + 1


def _uescape_decode(body: str, esc: str) -> str:
    """PostgreSQL Unicode escapes: <esc>XXXX, <esc>+XXXXXX, <esc><esc>; surrogate pairs combine; others fail closed."""
    out, i, n = [], 0, len(body)
    pending_high = None
    while i < n:
        c = body[i]
        if c != esc:
            if pending_high is not None:
                raise LexError("U& escape: high surrogate without low surrogate")
            out.append(c)
            i += 1
            continue
        if i + 1 < n and body[i + 1] == esc:
            if pending_high is not None:
                raise LexError("U& escape: high surrogate without low surrogate")
            out.append(esc)
            i += 2
            continue
        if i + 1 < n and body[i + 1] == "+":
            digits, i2 = body[i + 2:i + 8], i + 8
            if len(digits) != 6 or not set(digits) <= HEX:
                raise LexError("U& escape: invalid +XXXXXX escape")
        else:
            digits, i2 = body[i + 1:i + 5], i + 5
            if len(digits) != 4 or not set(digits) <= HEX:
                raise LexError("U& escape: invalid XXXX escape")
        cp = int(digits, 16)
        if cp == 0 or cp > 0x10FFFF:
            raise LexError("U& escape: invalid code point")
        if 0xD800 <= cp <= 0xDBFF:
            if pending_high is not None:
                raise LexError("U& escape: two high surrogates")
            pending_high = cp
        elif 0xDC00 <= cp <= 0xDFFF:
            if pending_high is None:
                raise LexError("U& escape: low surrogate without high surrogate")
            out.append(chr(0x10000 + ((pending_high - 0xD800) << 10) + (cp - 0xDC00)))
            pending_high = None
        else:
            if pending_high is not None:
                raise LexError("U& escape: high surrogate without low surrogate")
            out.append(chr(cp))
        i = i2
    if pending_high is not None:
        raise LexError("U& escape: high surrogate at end")
    return "".join(out)


def _unicode_token(src: str, i: int):
    """U&"..." / U&'...' at src[i] (r8, S11-M6-01): ((kind, decoded), end index), with an optional UESCAPE 'c'."""
    q = src[i + 2]
    body, j = _quoted(src, i + 2, q)
    esc, k = "\\", _skip_blank(src, j)
    if src[k:k + 7].lower() == "uescape" and not (k + 7 < len(src) and (src[k + 7].isalnum() or src[k + 7] in "_$")):
        m = _skip_blank(src, k + 7)
        if not (src[m:m + 1] == "'" and m + 2 < len(src) and src[m + 2] == "'"):
            raise LexError("UESCAPE without a one-character string")
        esc = src[m + 1]
        if esc in HEX or esc in "+'\"" or esc.isspace():
            raise LexError(f"invalid UESCAPE character {esc!r}")
        j = m + 3
    return ("qid" if q == '"' else "str", _uescape_decode(body, esc)), j


def lex(src: str) -> list:
    """Tokens: ('id', folded), ('qid', exact), ('str', text), ('dol', body), ('num', t), ('op', t), ('param', t)."""
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c.isspace():
            i += 1
        elif src.startswith("--", i):
            j = src.find("\n", i)
            i = n if j < 0 else j + 1
        elif src.startswith("/*", i):
            i = _skip_comment(src, i)                       # r9: the shared depth-aware scanner
        elif c in "eE" and i + 1 < n and src[i + 1] == "'":
            raise LexError("E'' string outside the grammar")
        elif c in "uU" and src.startswith("&", i + 1) and i + 2 < n and src[i + 2] in "'\"":
            tok, i = _unicode_token(src, i)                 # r8 (S11-M6-01): normalised U& identifier / string
            out.append(tok)
        elif c == "'":
            j, buf = i + 1, []
            while True:
                k = src.find("'", j)
                if k < 0:
                    raise LexError("unterminated string")
                buf.append(src[j:k])
                if k + 1 < n and src[k + 1] == "'":
                    buf.append("'")
                    j = k + 2
                    continue
                i = k + 1
                break
            out.append(("str", "".join(buf)))
        elif c == '"':
            j, buf = i + 1, []
            while True:
                k = src.find('"', j)
                if k < 0:
                    raise LexError("unterminated identifier")
                buf.append(src[j:k])
                if k + 1 < n and src[k + 1] == '"':
                    buf.append('"')
                    j = k + 2
                    continue
                i = k + 1
                break
            out.append(("qid", "".join(buf)))
        elif c == "$" and DOLLAR.match(src, i):
            tag = DOLLAR.match(src, i).group(0)
            k = src.find(tag, i + len(tag))
            if k < 0:
                raise LexError("unterminated dollar quote")
            out.append(("dol", src[i + len(tag):k]))
            i = k + len(tag)
        elif c == "$" and i + 1 < n and src[i + 1].isdigit():
            j = i + 1
            while j < n and src[j].isdigit():
                j += 1
            out.append(("param", src[i:j]))
            i = j
        elif IDENT.match(src, i):
            m = IDENT.match(src, i)
            out.append(("id", m.group(0).lower()))      # unquoted identifiers and keywords fold to lower case
            i = m.end()
        elif c.isdigit():
            m = re.compile(r"\d+(\.\d+)?").match(src, i)
            out.append(("num", m.group(0)))
            i = m.end()
        else:
            m = re.compile(r"::|<>|<=|>=|!=|\|\||->>|->|#>>|#>|=>|[-+*/<>=~!@#%^&|`?(),;.\[\]:{}]").match(src, i)
            if not m:
                raise LexError(f"character {c!r}")
            out.append(("op", m.group(0)))
            i = m.end()
    return out


def split(tokens: list) -> list:
    stmts, cur = [], []
    for t in tokens:
        if t == ("op", ";"):
            if cur:
                stmts.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur:
        stmts.append(cur)
    return stmts


def words(stmt: list, k: int) -> tuple:
    return tuple(t[1] for t in stmt[:k] if t[0] == "id")[:k]


# ---------------------------------------------------------------- grammar (M6-PX r5 §2.5)
STATEMENT_CLASSES = [  # leading keyword sequences, matched longest first
    ("alter", "policy"), ("alter", "table"),
    ("create", "constraint", "trigger"), ("create", "domain"), ("create", "function"), ("create", "or", "replace", "function"),
    ("create", "index"), ("create", "unique", "index"), ("create", "policy"), ("create", "role"), ("create", "schema"),
    ("create", "table"), ("create", "trigger"), ("create", "view"), ("create", "or", "replace", "view"),
    ("comment", "on"), ("do",), ("grant",), ("insert", "into"), ("revoke",), ("select",),
    ("begin",), ("commit",),
]
GRANT_PRIVS = {"select", "insert", "update", "delete", "truncate", "references", "trigger", "usage", "execute", "create",
               "all", "privileges", "connect", "temporary", "temp"}
DYN_CLASSES = [("select",), ("update",), ("create", "trigger"), ("create", "constraint", "trigger"), ("create", "index"),
               ("alter", "table")]
DYN_FORBIDDEN = {"grant", "revoke", "owner", "role", "authorization", "definer", "privileges", "policy", "do",
                 "function", "procedure", "language", "extension", "copy", "execute"}
DYN_EXEC_TRIGGER_TAIL = ("execute", "function")          # inside CREATE [CONSTRAINT] TRIGGER literals only
EXEC_BUILTINS = {"query_to_xml", "query_to_xmlschema", "query_to_xml_and_xmlschema", "cursor_to_xml",
                 "cursor_to_xmlschema", "dblink", "dblink_exec", "dblink_open", "dblink_send_query", "lo_import",
                 "lo_export", "pg_read_file", "pg_read_binary_file"}
BODY_LANGS = {"plpgsql", "sql"}


F1_END = {("op", ";"), ("id", "into"), ("id", "using"), None}
SPEC = re.compile(r"%(?:([1-9][0-9]*)\$)?(-)?([0-9]+|\*(?:[1-9][0-9]*\$)?)?([sIL%])")


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def tok_sha(tokens: list) -> str:
    return sha(json.dumps(tokens, ensure_ascii=True, separators=(",", ":")))


def matching_paren(toks: list, open_idx: int):
    depth = 0
    for j in range(open_idx, len(toks)):
        if toks[j] == ("op", "("):
            depth += 1
        elif toks[j] == ("op", ")"):
            depth -= 1
            if depth == 0:
                return j
    return None


PH_I = "dpt_m6px_placeholder_i"                          # r8: marks every %I site in the lexed F1 literal


def format_specs(lit: str, mark_i: bool = False):
    """PostgreSQL format(): %[position][flags][width]type with type s, I, L, or %%. Returns (lexable text, #s) or (None, 0)."""
    out, i, n_s = [], 0, 0
    while i < len(lit):
        if lit[i] != "%":
            out.append(lit[i])
            i += 1
            continue
        m = SPEC.match(lit, i)
        if not m or (m.group(4) == "%" and (m.group(1) or m.group(2) or m.group(3))):
            return None, 0
        # r9 (S12-M6-01): the %I marker is NOT padded, so identifier characters adjacent to %I stay in the same
        # lexed identifier (`%I_xml(` -> one identifier containing the marker), as PostgreSQL would concatenate them
        out.append({"I": (PH_I if mark_i else "x"), "L": "'x'", "s": "x", "%": "%"}[m.group(4)])
        n_s += m.group(4) == "s"
        i = m.end()
    return "".join(out), n_s


# The only `%s` sites admitted (M6-PX r6 §2.5 P-1..P-4). Key: statement, statement-token sha256 (freezes every assignment
# of the argument variables in that statement), literal sha256, argument-token sha256, placeholder count.
PINNED_S = [
    ("005_contract_functions.sql#19", "21049ec8cf88eab48b397fb857b47f876277d0ba1c9fa715eb2b45fc44fc2fbd",
     "8cea845e7cf2408a51a39bb4b9017cb224fb90e1253fe4e7e0356d0b7f2d8961",
     "65b5e64c97bcfd11d92896ae6d0f4f348d60e7b49e0163c77afe735f579caf3a", 1,
     "P-1 materialize_scalar: %s <- typ, assigned only by CASE col WHEN ... THEN one of the constants "
     "'smallint','numeric(8,3)','uuid' ELSE 'text' END; closed set of four type names"),
    ("005_contract_functions.sql#20", "3a967928452b44a6a535463d83cc986c1f3a10837b44139ed329bcbf7cd5817a",
     "4b200a87d936b51c9ee1129843faf7e3fd05b5b27bb1bd6ee0971664d95b3346",
     "8ecfe74c38f6313d375d58b2f7978365f02053aea1e92e1d7ae631cb223d011b", 1,
     "P-2 selection count: %s <- expected, assigned only by CASE: ' AND role='||quote_literal(..), "
     "' AND category='||quote_literal(..), or ''; two fixed predicate shapes with a quote_literal-escaped value"),
    ("006_media_and_deferred_contracts.sql#7", "3df2b5a7bb45e9c22873b6c17d7f0fee701e14a977244c3813c857b23f7b12c4",
     "30e073e706c23b84f29b028a236648dda742836798a3ae22221bfb3a87a49e6f",
     "ceb564577837d1204f27c8604ddd38693cc5a8929a4334eb005661bfbbc2cd65", 1,
     "P-3 d_targets trigger: %s <- cols, assigned only by string_agg(quote_literal(a.attname),',') over "
     "pg_attribute; a comma list of quote_literal-escaped trigger arguments"),
    ("006_media_and_deferred_contracts.sql#17", "950bb7229d15361e4369c127cf03d3791d18095b5ee6a7cfe21d5d3bdc501be3",
     "b185deb6215430c45c6ce484c645ee3b94b17ea48960f54d38088552e5cba4da",
     "88a937685a1aa4cfa6ba93ef6db508160665d3914a9df8bdb44b6cb6a68936fa", 2,
     "P-4 FK index: first %s <- f.conrelid::regclass (regclass output, identifier-quoted by PostgreSQL); second %s <- "
     "cols, assigned only by string_agg(quote_ident(a.attname),',' ORDER BY k.ord); identifiers only"),
]
PINNED_S_KEYS = {tuple(p[:5]) for p in PINNED_S}


def names_dpt_guard(tokens: list) -> bool:
    return any((t[0] == "id" and t[1] == "dpt_guard") or (t[0] == "qid" and t[1] == "dpt_guard") for t in tokens)


class Scan:
    def __init__(self):
        self.findings, self.statements, self.dynamic, self.fmt_expr, self.s_sites = [], [], [], [], []
        self.stmt_sha = ""

    def fail(self, where: str, code: str, detail: str = ""):
        self.findings.append(f"{code}|{where}|{detail}")

    def classify(self, where: str, stmt: list) -> None:
        self.stmt_sha = tok_sha(stmt)
        ws = tuple(t[1] if t[0] == "id" else "\x00" for t in stmt[:4])
        cls = None
        for c in sorted(STATEMENT_CLASSES, key=len, reverse=True):
            if ws[:len(c)] == c:
                cls = c
                break
        if cls is None:
            self.fail(where, "cond2:unclassified statement", " ".join(w for w in ws if w != "\x00"))
            return
        name = " ".join(cls)
        if cls in (("grant",), ("revoke",)):
            name += self.grant_shape(where, stmt)
        self.statements.append(name)
        if cls == ("do",) or "function" in cls:
            self.body(where, stmt, cls)
        else:
            for t in stmt:
                if t[0] == "dol":
                    self.fail(where, "cond2:dollar string outside a routine body")
        self.code(where, stmt, nested=False)

    def grant_shape(self, where: str, stmt: list) -> str:
        depth, flat = 0, []                                  # column lists "(a, b)" are not privilege words
        for t in stmt:
            depth += t == ("op", "(")
            if depth == 0 and t[0] == "id":
                flat.append(t[1])
            depth -= t == ("op", ")")
        ids = flat
        if "on" not in ids:
            self.fail(where, "cond2:role membership grant/revoke", " ".join(ids[:6]))
            return " membership"
        head = ids[1:ids.index("on")]
        head = [w for w in head if w not in ("option", "for")]
        if not set(head) <= GRANT_PRIVS | {"grant"}:
            self.fail(where, "cond2:unclassified grant privilege", " ".join(head))
        on = stmt[[i for i, t in enumerate(stmt) if t == ("id", "on")][0]:]
        if names_dpt_guard(on):
            self.fail(where, "cond2:GRANT naming dpt_guard" if stmt[0][1] == "grant" else "cond2:REVOKE naming dpt_guard")
        obj = ids[ids.index("on") + 1] if ids.index("on") + 1 < len(ids) else "?"
        return " " + (obj if obj in ("schema", "function", "functions", "table", "sequence", "all") else "table(implicit)")

    def body(self, where: str, stmt: list, cls: tuple) -> None:
        dols = [t for t in stmt if t[0] == "dol"]
        strs_after_as = [i for i, t in enumerate(stmt) if t == ("id", "as") and i + 1 < len(stmt) and stmt[i + 1][0] == "str"]
        if strs_after_as:
            self.fail(where, "cond2:routine body not dollar-quoted")
        if len(dols) != 1:
            self.fail(where, "cond2:routine body count", str(len(dols)))
            return
        ids = [t[1] for t in stmt if t[0] == "id"]
        lang = ids[ids.index("language") + 1] if "language" in ids else ("plpgsql" if cls == ("do",) else None)
        if lang not in BODY_LANGS:
            self.fail(where, "cond2:routine language", str(lang))
            return
        try:
            inner = lex(dols[0][1])
        except LexError as exc:
            self.fail(where, "cond2:body lex", str(exc))
            return
        for t in inner:
            if t[0] == "dol":
                self.fail(where, "cond2:nested dollar string in body")
        self.body_statements(where, inner, lang)          # r7 (S10-M6-01)
        self.code(where, inner, nested=True)

    # ------------------------------------------------------------ r7: bounded body statement grammar (S10-M6-01)
    def _scan_to(self, seg: list, i: int, stop: str):
        """Index just past the first `stop` keyword at parenthesis depth 0 outside CASE ... END expressions, or None."""
        depth = case = 0
        for j in range(i, len(seg)):
            t = seg[j]
            if t == ("op", "(") or t == ("op", "["):
                depth += 1
            elif t == ("op", ")") or t == ("op", "]"):
                depth -= 1
            elif depth == 0 and t == ("id", "case"):
                case += 1
            elif depth == 0 and case and t == ("id", "end"):
                case -= 1
            elif depth == 0 and not case and t == ("id", stop):
                return j + 1
        return None

    def body_statements(self, where: str, inner: list, lang: str) -> None:
        state = "exec" if lang == "sql" else "start"
        for seg in split(inner):
            i, n = 0, len(seg)
            while i < n:                                     # strip plpgsql control prefixes
                t = seg[i]
                if seg[i:i + 2] == [("op", "<"), ("op", "<")] and i + 4 < n and seg[i + 2][0] == "id" \
                        and seg[i + 3:i + 5] == [("op", ">"), ("op", ">")]:
                    i += 5
                elif lang == "plpgsql" and t == ("id", "declare"):
                    state, i = "declare", i + 1
                elif lang == "plpgsql" and t == ("id", "begin"):
                    state, i = "exec", i + 1
                elif lang == "plpgsql" and t in (("id", "exception"), ("id", "else"), ("id", "loop")):
                    i += 1
                elif lang == "plpgsql" and t in (("id", "if"), ("id", "elsif"), ("id", "when")):
                    j = self._scan_to(seg, i + 1, "then")
                    if j is None:
                        self.fail(where, "cond2:unclassified body statement", "control without THEN")
                        i = n
                        break
                    i = j
                elif lang == "plpgsql" and t in (("id", "for"), ("id", "foreach"), ("id", "while")):
                    j = self._scan_to(seg, i + 1, "loop")
                    if j is None:
                        self.fail(where, "cond2:unclassified body statement", "loop header without LOOP")
                        i = n
                        break
                    i = j
                elif lang == "plpgsql" and t == ("id", "case") and state == "exec" and i == 0:
                    j = self._scan_to(seg, i + 1, "when")    # CASE statement: CASE [expr] WHEN ... THEN
                    if j is None:
                        self.fail(where, "cond2:unclassified body statement", "CASE without WHEN")
                        i = n
                        break
                    i = j - 1
                else:
                    break
            rest = seg[i:]
            if not rest:
                continue
            self.body_statement(where, rest, state, lang)

    BODY_CLASSES = [("select",), ("perform",), ("insert", "into"), ("update",), ("delete", "from"), ("with",),
                    ("return",), ("raise",), ("execute",), ("null",), ("continue",), ("exit",),
                    ("get", "diagnostics"), ("assert",)]

    ROLE_SAFE_OPTIONS = {"nologin", "nosuperuser", "nobypassrls", "nocreatedb", "nocreaterole", "noreplication",
                         "inherit", "noinherit"}

    def body_statement(self, where: str, rest: list, state: str, lang: str) -> None:
        ws = tuple(t[1] if t[0] == "id" else "\x00" for t in rest[:3])
        if lang == "plpgsql" and rest[0] == ("id", "end") and all(t[0] == "id" for t in rest[1:]) and len(rest) <= 2:
            self.statements.append("body:end")
            return
        if lang == "plpgsql" and state == "declare":
            if rest[0][0] in ("id", "qid") and len(rest) >= 2 and rest[1][0] in ("id", "qid") \
                    and ws[0] not in ("grant", "revoke"):
                self.statements.append("body:declaration")
                return
            self.fail(where, "cond2:unclassified body statement", "declaration " + " ".join(w for w in ws if w != "\x00"))
            return
        if state == "start":
            self.fail(where, "cond2:unclassified body statement", "before BEGIN: " + " ".join(w for w in ws if w != "\x00"))
            return
        if ws[0] in ("grant", "revoke"):
            self.statements.append("body:" + ws[0] + self.grant_shape(where, rest))
            return
        if ws[:2] == ("create", "role"):                     # bounded: name and NO-privilege attributes only
            opts = [t[1] if t[0] == "id" else t[0] for t in rest[3:]]
            bad = [o for o in opts if o not in self.ROLE_SAFE_OPTIONS]
            if len(rest) < 3 or rest[2][0] not in ("id", "qid") or bad:
                self.fail(where, "cond2:nested CREATE ROLE option", " ".join(map(str, bad[:4])))
                return
            self.statements.append("body:create role")
            return
        for c in sorted(self.BODY_CLASSES, key=len, reverse=True):
            if ws[:len(c)] == c:
                self.statements.append("body:" + " ".join(c))
                return
        if lang == "plpgsql":                                # assignment: target [. field] [[...]] := | = expr
            j = 0
            if rest[0][0] in ("id", "qid"):
                j = 1
                while j + 1 < len(rest) and rest[j] == ("op", ".") and rest[j + 1][0] in ("id", "qid"):
                    j += 2
                if j < len(rest) and rest[j] == ("op", "["):
                    depth = 0
                    for k in range(j, len(rest)):
                        depth += rest[k] == ("op", "[")
                        depth -= rest[k] == ("op", "]")
                        if depth == 0:
                            break
                    j = k + 1
                if rest[j:j + 2] == [("op", ":"), ("op", "=")] or rest[j:j + 1] == [("op", "=")]:
                    self.statements.append("body:assignment")
                    return
        self.fail(where, "cond2:unclassified body statement", " ".join(w for w in ws if w != "\x00"))

    def code(self, where: str, toks: list, nested: bool) -> None:
        for i, t in enumerate(toks):
            if t[0] in ("id", "qid") and t[1].lower() in EXEC_BUILTINS:   # r7: quoted identifiers too (S10-M6-01)
                self.fail(where, "cond2:SQL-executing builtin", t[1])
            if not nested:
                continue
            if t == ("id", "execute"):
                nxt = toks[i + 1] if i + 1 < len(toks) else None
                if nxt in (("id", "function"), ("id", "procedure")):
                    continue                                # static trigger clause of a CREATE TRIGGER in a body
                if nxt == ("id", "on"):
                    continue                                # r7: privilege word of a nested GRANT/REVOKE (classified above)
                if nxt == ("id", "format") and i + 4 < len(toks) and toks[i + 2] == ("op", "(") and toks[i + 3][0] == "str" \
                        and toks[i + 4] in (("op", ","), ("op", ")")):
                    close = matching_paren(toks, i + 2)
                    if close is None:
                        self.fail(where, "cond2:unclassified dynamic SQL", "unbalanced format()")
                        continue
                    after = toks[close + 1] if close + 1 < len(toks) else None
                    if after not in F1_END:
                        self.fail(where, "cond2:unclassified dynamic SQL", "expression continues after format(): " +
                                  " ".join(x[1] for x in toks[close + 1:close + 4]))
                        continue
                    args = toks[i + 5:close] if toks[i + 4] == ("op", ",") else []
                    self.dynamic_literal(where, toks[i + 3][1], args)
                    continue
                self.fail(where, "cond2:unclassified dynamic SQL", " ".join(x[1] for x in toks[i:i + 4]))
            if t == ("id", "format") and i + 1 < len(toks) and toks[i + 1] == ("op", "(") and \
                    not (i > 0 and toks[i - 1] == ("id", "execute")):
                self.fmt_expr.append(where)                 # F2: value expression; executing it needs EXECUTE (rejected)

    def dynamic_literal(self, where: str, lit: str, args: list) -> None:
        subst, n_s = format_specs(lit)
        if subst is None:
            self.fail(where, "cond2:dynamic literal format spec", lit[:40])
            return
        try:
            dt = lex(subst)
        except LexError as exc:
            self.fail(where, "cond2:dynamic literal lex", str(exc))
            return
        if ("op", ";") in dt:
            self.fail(where, "cond2:dynamic literal with several statements")
        ws = tuple(t[1] for t in dt[:3] if t[0] == "id")
        cls = next((c for c in sorted(DYN_CLASSES, key=len, reverse=True) if ws[:len(c)] == c), None)
        if cls is None:
            self.fail(where, "cond2:unclassified dynamic form", " ".join(ws))
            return
        ids = [t[1] for t in dt if t[0] == "id"]
        allowed_exec = cls in (("create", "trigger"), ("create", "constraint", "trigger"))
        for j, w in enumerate(ids):
            if w in DYN_FORBIDDEN:
                if allowed_exec and w in DYN_EXEC_TRIGGER_TAIL and tuple(ids[j:j + 2]) == DYN_EXEC_TRIGGER_TAIL or \
                        (allowed_exec and w == "function" and j > 0 and ids[j - 1] == "execute"):
                    continue
                self.fail(where, "cond2:dynamic GRANT" if w in ("grant", "revoke") else "cond2:forbidden token in dynamic form", w)
        if cls == ("alter", "table") and ids[3:5] != ["add", "constraint"] and "add" not in ids[2:5]:
            self.fail(where, "cond2:dynamic ALTER TABLE other than ADD CONSTRAINT", " ".join(ids[:6]))
        if names_dpt_guard(dt) and cls not in (("create", "trigger"), ("create", "constraint", "trigger")):
            self.fail(where, "cond2:dynamic form naming dpt_guard")
        for t in dt:                                         # r8 (S11-M6-01): builtins inside the F1 literal
            if t[0] in ("id", "qid") and t[1].lower() in EXEC_BUILTINS:
                self.fail(where, "cond2:SQL-executing builtin in dynamic form", t[1])
        try:                                                 # r8: a %I in call position could construct a builtin
            mt = lex(format_specs(lit, mark_i=True)[0])
        except LexError as exc:                              # r9: the marked text must lex too, or fail closed
            self.fail(where, "cond2:dynamic literal lex", str(exc))
            mt = []
        for k, t in enumerate(mt):                           # r9: any (quoted) identifier CONTAINING the marker
            if t[0] in ("id", "qid") and PH_I in t[1].lower() and k + 1 < len(mt) and mt[k + 1] == ("op", "("):
                self.fail(where, "cond2:identifier-constructed call in dynamic form")
        if n_s:
            key = (where, self.stmt_sha, sha(lit), tok_sha(args), n_s)
            self.s_sites.append("|".join(map(str, key)))
            if key not in PINNED_S_KEYS:
                self.fail(where, "cond2:unpinned %s site", f"{n_s} placeholder(s)")
        self.dynamic.append(" ".join(cls))

    def file(self, name: str, text: str) -> None:
        try:
            toks = lex(text)
        except LexError as exc:
            self.fail(name, "cond2:lex", str(exc))
            return
        for k, stmt in enumerate(split(toks), 1):
            self.classify(f"{name}#{k}", stmt)


def canon(lines) -> str:
    return hashlib.sha256("\n".join(sorted(lines)).encode()).hexdigest()


G = "cond2:GRANT naming dpt_guard"
U = "cond2:unclassified dynamic SQL"
FIXTURES = {  # NC-M6PX-15..17 and clean controls (synthetic text, never a migration file); exact expected diagnostic sets
    "NC15_direct": ("GRANT EXECUTE ON FUNCTION dpt_guard.principal_id() TO dpt_runtime;", [G]),
    "NC16_quoted": ('GRANT EXECUTE ON FUNCTION "dpt_guard".principal_id() TO dpt_runtime;', [G]),
    "NC16_folded": ("GRANT EXECUTE ON FUNCTION DPT_Guard.principal_id() TO dpt_runtime;", [G]),
    "NC16_clean_quoted_mixed": ('GRANT EXECUTE ON FUNCTION "DPT_Guard".principal_id() TO dpt_runtime;', []),
    "NC17_format": ("DO $$ BEGIN EXECUTE format('GRANT USAGE ON SCHEMA %I TO dpt_runtime', 'dpt_guard'); END $$;",
                    ["cond2:unclassified dynamic form"]),
    "NC17_concat": ("DO $$ BEGIN EXECUTE 'GR' || 'ANT USAGE ON SCHEMA dpt_guard TO dpt_runtime'; END $$;", [U]),
    "NC17_variable": ("DO $$ DECLARE v_sql text := 'x'; BEGIN EXECUTE v_sql; END $$;", [U]),
    "NC17b_format_tail": ("DO $$ BEGIN EXECUTE format('SELECT 1; GRANT USAGE ON SCHEMA dpt_guard TO x'); END $$;",
                          ["cond2:dynamic GRANT", "cond2:dynamic form naming dpt_guard",
                           "cond2:dynamic literal with several statements"]),
    "NC17c_format_var_first": ("DO $$ DECLARE f text := 'GRANT'; BEGIN EXECUTE format(f || ' USAGE ON SCHEMA dpt_guard TO x'); END $$;",
                               [U]),
    "NC17d_alter_default": ("ALTER DEFAULT PRIVILEGES IN SCHEMA dpt_guard GRANT EXECUTE ON FUNCTIONS TO x;",
                            ["cond2:unclassified statement"]),
    "NC17e_membership": ("GRANT dpt_runtime TO dpt_catalogue_reader;", ["cond2:role membership grant/revoke"]),
    "NC17f_builtin": ("SELECT query_to_xml('GRANT USAGE ON SCHEMA dpt_guard TO x', true, true, '');",
                      ["cond2:SQL-executing builtin"]),
    "NC17g_non_dollar_body": ("CREATE FUNCTION public.f() RETURNS void LANGUAGE sql AS 'SELECT 1';",
                              ["cond2:routine body count", "cond2:routine body not dollar-quoted"]),
    "NC17h_language": ("CREATE FUNCTION public.f() RETURNS void LANGUAGE plpython3u AS $$ pass $$;", ["cond2:routine language"]),
    "NC17i_alter_owner": ("ALTER FUNCTION dpt_guard.principal_id() OWNER TO x;", ["cond2:unclassified statement"]),
    "NC17j_set_role": ("SET ROLE dpt_runtime;", ["cond2:unclassified statement"]),
    # r6 additions (Codex round-2 R2-01/R2-02)
    "NC17k_trailing_concat": ("DO $$ BEGIN EXECUTE format('SELECT 1') || '; GRANT USAGE ON SCHEMA dpt_guard TO x'; END $$;", [U]),
    "NC17l_unpinned_s": ("DO $$ DECLARE v text := 'GRANT USAGE ON SCHEMA dpt_guard TO x'; BEGIN EXECUTE format('SELECT 1; %s', v); END $$;",
                         ["cond2:dynamic literal with several statements", "cond2:unpinned %s site"]),
    "NC17m_unpinned_s_plain": ("DO $$ DECLARE v text := 'x'; BEGIN EXECUTE format('SELECT %s', v); END $$;",
                               ["cond2:unpinned %s site"]),
    "NC17n_positional_s": ("DO $$ DECLARE v text := 'x'; BEGIN EXECUTE format('SELECT %1$s', v); END $$;",
                           ["cond2:unpinned %s site"]),
    "NC17o_width_s": ("DO $$ DECLARE v text := 'x'; BEGIN EXECUTE format('SELECT %-5s', v); END $$;",
                      ["cond2:unpinned %s site"]),
    "NC17p_bad_spec": ("DO $$ BEGIN EXECUTE format('SELECT %d', 1); END $$;", ["cond2:dynamic literal format spec"]),
    "NC17q_unbalanced": ("DO $$ BEGIN EXECUTE format('SELECT 1'; END $$;", [U]),
    "NC17r_pinned_literal_other_stmt": ("DO $$ DECLARE tbl text; col text; expected text := '; GRANT x'; n int; BEGIN "
                                        "EXECUTE format('SELECT count(*) FROM dpt.%I WHERE access_scope_id=$1 AND %I=$2%s',tbl,col,expected)"
                                        " INTO n USING 1, 2; END $$;", ["cond2:unpinned %s site"]),
    "NC17s_clean_into_using": ("DO $$ DECLARE n int; BEGIN EXECUTE format('SELECT count(*) FROM dpt.%I', 'brands') INTO n USING 1; END $$;", []),
    "NC17t_clean_percent_literal": ("DO $$ BEGIN EXECUTE format('SELECT 7 %% 3'); END $$;", []),
    # r7 additions (S10-M6-01): nested direct statements, quoted builtins, unknown body forms, harmless grant text
    "NC17u_nested_direct_grant": ("DO $$ BEGIN GRANT USAGE ON SCHEMA dpt_guard TO dpt_runtime; END $$;", [G]),
    "NC17v_nested_grant_quoted_in_function": ('CREATE FUNCTION public.f() RETURNS void LANGUAGE plpgsql AS $$ BEGIN '
                                              'GRANT EXECUTE ON FUNCTION "dpt_guard".principal_id() TO x; END $$;', [G]),
    "NC17w_nested_grant_in_if": ("DO $$ BEGIN IF true THEN GRANT EXECUTE ON ALL FUNCTIONS IN SCHEMA DPT_GUARD TO x; END IF; END $$;", [G]),
    "NC17x_nested_grant_sql_function": ("CREATE FUNCTION public.f() RETURNS void LANGUAGE sql AS $$ "
                                        "GRANT USAGE ON SCHEMA dpt_guard TO x $$;", [G]),
    "NC17y_nested_membership": ("DO $$ BEGIN GRANT dpt_runtime TO x; END $$;", ["cond2:role membership grant/revoke"]),
    "NC17z_quoted_builtin": ("SELECT \"query_to_xml\"('GRANT USAGE ON SCHEMA dpt_guard TO x', true, true, '');",
                             ["cond2:SQL-executing builtin"]),
    "NC17aa_quoted_builtin_nested": ("DO $$ BEGIN PERFORM pg_catalog.\"query_to_xml\"('SELECT 1', true, true, ''); END $$;",
                                     ["cond2:SQL-executing builtin"]),
    "NC17ab_unknown_body_set_role": ("DO $$ BEGIN SET ROLE dpt_runtime; END $$;", ["cond2:unclassified body statement"]),
    "NC17ac_unknown_body_alter_default": ("DO $$ BEGIN ALTER DEFAULT PRIVILEGES IN SCHEMA dpt_guard GRANT EXECUTE ON FUNCTIONS TO x; "
                                          "END $$;", ["cond2:unclassified body statement"]),
    "NC17ad_unknown_body_call": ("DO $$ BEGIN CALL public.p(); END $$;", ["cond2:unclassified body statement"]),
    "NC17ae_nested_create_role_membership": ("DO $$ BEGIN CREATE ROLE x NOLOGIN IN ROLE dpt_runtime; END $$;",
                                             ["cond2:nested CREATE ROLE option"]),
    "NC17af_clean_harmless_grant_text": ("DO $$ BEGIN RAISE NOTICE 'grant usage on schema dpt_guard'; END $$; "
                                         "COMMENT ON SCHEMA public IS 'no GRANT on dpt_guard here';", []),
    "NC17ag_clean_nested_role": ("DO $$ BEGIN IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname='x') THEN "
                                 "CREATE ROLE x NOLOGIN NOSUPERUSER NOBYPASSRLS; END IF; END $$;", []),
}
B = "cond2:SQL-executing builtin"
BD = "cond2:SQL-executing builtin in dynamic form"
IC = "cond2:identifier-constructed call in dynamic form"
FIXTURES_R8 = {  # r8 (S11-M6-01): NC-M6PX-17e; inert synthetic text, never executed against a database
    "NC17ah_uescape_grant_top": ('GRANT EXECUTE ON FUNCTION U&"dpt\\005fguard".principal_id() TO x;', [G]),
    "NC17ai_uescape_grant_nested": ('DO $$ BEGIN GRANT USAGE ON SCHEMA u&"\\0064pt_guard" TO x; END $$;', [G]),
    "NC17aj_uescape_custom_nested": ("DO $$ BEGIN GRANT USAGE ON SCHEMA U&\"dpt!005fguard\" UESCAPE '!' TO x; END $$;", [G]),
    "NC17ak_uescape_six_digit": ('GRANT USAGE ON SCHEMA U&"dpt\\+00005fguard" TO x;', [G]),
    "NC17al_uescape_builtin": ("SELECT U&\"query\\005fto\\005fxml\"('SELECT 1', true, true, '');", [B]),
    "NC17am_uescape_builtin_custom": ("SELECT U&\"query#005fto#005fxml\" UESCAPE '#' ('SELECT 1', true, true, '');", [B]),
    "NC17an_f1_builtin_plain": ("DO $$ BEGIN EXECUTE format('SELECT query_to_xml(%L, true, true, %L)', 'SELECT 1', ''); END $$;", [BD]),
    "NC17ao_f1_builtin_quoted": ("DO $$ BEGIN EXECUTE format('SELECT \"query_to_xml\"(%L, true, true, %L)', 'x', ''); END $$;", [BD]),
    "NC17ap_f1_builtin_uescape": ("DO $$ BEGIN EXECUTE format('SELECT U&\"query\\005fto\\005fxml\"(%L, true, true, %L)', 'x', ''); "
                                  "END $$;", [BD]),
    "NC17aq_f1_uescape_string_format": ("DO $$ BEGIN EXECUTE format(U&'SELECT query\\005fto\\005fxml(%L, true, true, %L)', 'x', ''); "
                                        "END $$;", [BD]),
    "NC17ar_f1_identifier_constructed": ("DO $$ BEGIN EXECUTE format('SELECT %I(%L, true, true, %L)', 'query_to_xml', 'x', ''); "
                                         "END $$;", [IC]),
    "NC17as_f1_qualified_constructed": ("DO $$ DECLARE v text := 'query_to_xml'; BEGIN "
                                        "EXECUTE format('SELECT pg_catalog.%1$I (%2$L, true, true, %3$L)', v, 'x', ''); END $$;", [IC]),
    "NC17at_uescape_bad_escape": ('GRANT USAGE ON SCHEMA U&"dpt\\zz5fguard" TO x;', ["cond2:lex"]),
    "NC17au_uescape_bad_escape_char": ("GRANT USAGE ON SCHEMA U&\"dpt+005fguard\" UESCAPE '+' TO x;", ["cond2:lex"]),
    "NC17av_uescape_code_point_zero": ('GRANT USAGE ON SCHEMA U&"dpt\\0000guard" TO x;', ["cond2:lex"]),
    "NC17aw_uescape_lone_surrogate": ('GRANT USAGE ON SCHEMA U&"dpt\\d800guard" TO x;', ["cond2:lex"]),
    "NC17ax_clean_uescape_other_schema": ('COMMENT ON SCHEMA U&"publ\\0069c" IS \'no grant on dpt_guard\';', []),
    "NC17ay_clean_uescape_doubled_escape": ("GRANT USAGE ON SCHEMA U&\"a!!b\" UESCAPE '!' TO x;", []),
    "NC17az_clean_f1_identifier_not_called": ("DO $$ DECLARE n int; BEGIN EXECUTE format('SELECT count(*) FROM dpt.%I WHERE %I = $1', "
                                              "'brands', 'query_to_xml') INTO n USING 1; END $$;", []),
}
assert not set(FIXTURES_R8) & set(FIXTURES)
FIXTURES_R7_COUNT = len(FIXTURES)
FIXTURES.update(FIXTURES_R8)
FIXTURES_R9 = {  # r9 (S12-M6-01): NC-M6PX-17f; inert synthetic text, never executed against a database
    # (1) nested block comment between a U& token and its UESCAPE clause
    "NC17ba_uescape_nested_comment_grant": ("GRANT USAGE ON SCHEMA U&\"dpt!005fguard\" /* a /* b */ c */ UESCAPE '!' TO x;", [G]),
    "NC17bb_uescape_nested_comment_nested_body": ("DO $$ BEGIN GRANT USAGE ON SCHEMA U&\"dpt!005fguard\" /* a /* b */ */ "
                                                  "UESCAPE '!' TO x; END $$;", [G]),
    "NC17bc_uescape_nested_comment_builtin": ("SELECT U&\"query#005fto#005fxml\" /* x /* y */ z */ UESCAPE '#' "
                                              "('SELECT 1', true, true, '');", [B]),
    "NC17bd_uescape_deep_nested_comment": ("GRANT USAGE ON SCHEMA U&\"dpt!005fguard\" /*1/*2/*3*/2*/1*/ -- c\n UESCAPE '!' TO x;", [G]),
    "NC17be_uescape_unterminated_nested_comment": ("GRANT USAGE ON SCHEMA U&\"dpt!005fguard\" /* a /* b */ UESCAPE '!' TO x;",
                                                   ["cond2:lex"]),
    "NC17bf_f1_uescape_nested_comment_builtin": ("DO $$ BEGIN EXECUTE format('SELECT U&\"query!005fto!005fxml\" /* a /* b */ */ "
                                                 "UESCAPE ''!'' (%L, true, true, %L)', 'x', ''); END $$;", [BD]),
    # (2) %I with identifier characters adjacent (the constructed name is unknown): fail closed in call position
    "NC17bg_f1_identifier_suffix": ("DO $$ BEGIN EXECUTE format('SELECT %I_xml(%L, true,true,%L)', 'query_to', 'SELECT 1', ''); "
                                    "END $$;", [IC]),
    "NC17bh_f1_identifier_prefix": ("DO $$ BEGIN EXECUTE format('SELECT query_to_%I(%L, true, true, %L)', 'xml', 'x', ''); "
                                    "END $$;", [IC]),
    "NC17bi_f1_identifier_infix_positional": ("DO $$ BEGIN EXECUTE format('SELECT query%1$I_xml (%2$L, true, true, %3$L)', "
                                              "'_to', 'x', ''); END $$;", [IC]),
    "NC17bj_f1_identifier_quoted_adjacent": ("DO $$ BEGIN EXECUTE format('SELECT \"%I_xml\"(%L, true, true, %L)', 'query_to', "
                                             "'x', ''); END $$;", [IC]),
    "NC17bk_f1_identifier_comment_before_call": ("DO $$ BEGIN EXECUTE format('SELECT %I /* c /* d */ */ (%L, true, true, %L)', "
                                                 "'query_to_xml', 'x', ''); END $$;", [IC]),
    "NC17bl_f1_identifier_qualified_suffix": ("DO $$ BEGIN EXECUTE format('SELECT pg_catalog.%I_xml(%L, true, true, %L)', "
                                              "'query_to', 'x', ''); END $$;", [IC]),
    # clean controls: adjacency outside call position; nested comments that hide nothing
    "NC17bm_clean_f1_identifier_suffix_not_called": ("DO $$ DECLARE n int; BEGIN EXECUTE format('SELECT count(*) FROM dpt.%I_v "
                                                     "WHERE %I_id = $1', 'brands', 'brand') INTO n USING 1; END $$;", []),
    "NC17bn_clean_uescape_nested_comment_other": ("GRANT USAGE ON SCHEMA U&\"publ!0069c\" /* a /* b */ c */ UESCAPE '!' TO x;", []),
    "NC17bo_clean_nested_comment_hides_text": ("/* outer /* inner */ GRANT USAGE ON SCHEMA dpt_guard TO x; */ "
                                               "COMMENT ON SCHEMA public IS 'x';", []),
}
assert not set(FIXTURES_R9) & set(FIXTURES)
FIXTURES_R8_COUNT = len(FIXTURES)
FIXTURES.update(FIXTURES_R9)

PIN_MUTATION = ("005_contract_functions.sql", "'numeric(8,3)'", "'numeric(9,3)'",   # P-1 statement altered by one byte
                ["cond2:unpinned %s site|005_contract_functions.sql#19|1 placeholder(s)"], "stale %s pin: 005_contract_functions.sql#19")


def main(migdir: str, out: str) -> int:
    rec = {"schema": "dpt.m6px.r9.grammar.v1", "files": {}, "fixtures": {}, "failures": []}
    for name in sorted(f for f in os.listdir(migdir) if f.endswith(".sql")):
        s = Scan()
        raw = open(os.path.join(migdir, name), "rb").read().replace(b"\r\n", b"\n")
        s.file(name, raw.decode("utf-8"))
        rec["files"][name] = {"findings": s.findings, "statement_classes": sorted(set(s.statements)),
                              "statement_count": len(s.statements), "dynamic_f1": sorted(s.dynamic),
                              "format_expressions_f2": len(s.fmt_expr), "percent_s_sites": s.s_sites}
        grant_dg = [f for f in s.findings if f.startswith("cond2:GRANT naming dpt_guard")]
        others = [f for f in s.findings if not f.startswith(("cond2:GRANT naming dpt_guard", "cond2:REVOKE naming dpt_guard"))]
        if others:
            rec["failures"].append(f"{name}: unclassified {others}")
        if name[:3] <= "006" and (grant_dg or others):
            rec["failures"].append(f"{name}: condition 2 does not hold up to 006")
        rec["files"][name]["grant_naming_dpt_guard"] = len(grant_dg)
    seen = {tuple(x.split("|")[:4]) + (int(x.split("|")[4]),) for f in rec["files"].values() for x in f["percent_s_sites"]}
    rec["percent_s_pins"] = [{"key": list(p[:5]), "reason": p[5]} for p in PINNED_S]
    rec["percent_s_placeholders"] = sum(p[4] for p in PINNED_S)
    for stale in sorted(PINNED_S_KEYS - seen):
        rec["failures"].append(f"stale %s pin: {stale[0]}")
    for fid, (text, want) in FIXTURES.items():
        s = Scan()
        s.file(fid, text)
        codes = sorted({f.split("|")[0] for f in s.findings})
        ok = codes == sorted(want)                       # exact diagnostic set (r6; Codex round-2 R2-04)
        rec["fixtures"][fid] = {"expected": want, "codes": codes, "ok": ok}
        if not ok:
            rec["failures"].append(f"fixture {fid}: expected {want}, got {codes}")
    rec["fixture_count"] = len(FIXTURES)
    rec["fixture_count_r7_kept"] = FIXTURES_R7_COUNT
    rec["fixture_count_r8_added"] = len(FIXTURES_R8)
    rec["fixture_count_r8_kept"] = FIXTURES_R8_COUNT
    rec["fixture_count_r9_added"] = len(FIXTURES_R9)
    rec["fixtures_ok"] = sum(1 for v in rec["fixtures"].values() if v["ok"])
    # pin-mutation control (r7: counted separately from the fixtures): P-1 changed by one byte must fail closed
    fname, old, new, want_find, want_stale = PIN_MUTATION
    text = open(os.path.join(migdir, fname), "rb").read().replace(b"\r\n", b"\n").decode("utf-8")
    pm = {"file": fname, "replaced": [old, new], "occurrences": text.count(old)}
    s = Scan()
    s.file(fname, text.replace(old, new, 1))
    seen_m = {tuple(x.split("|")[:4]) + (int(x.split("|")[4]),) for x in s.s_sites}
    stale_m = sorted(k[0] for k in PINNED_S_KEYS - seen_m if k[0].startswith(fname))
    pm["findings"] = s.findings
    pm["stale"] = stale_m
    pm["ok"] = pm["occurrences"] >= 1 and s.findings == want_find and [f"stale %s pin: {x}" for x in stale_m] == [want_stale]
    rec["pin_mutation_control"] = pm
    if not pm["ok"]:
        rec["failures"].append(f"pin-mutation control: {pm}")
    rec["statement_classes_all"] = sorted({c for f in rec["files"].values() for c in f["statement_classes"]})
    rec["dynamic_classes_all"] = sorted({c for f in rec["files"].values() for c in f["dynamic_f1"]})
    rec["statement_classes_sha256"] = canon(rec["statement_classes_all"])
    rec["ok"] = not rec["failures"]
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(rec, fh, indent=1, sort_keys=True)
    print(json.dumps({"ok": rec["ok"], "failures": rec["failures"], "classes": rec["statement_classes_all"],
                      "fixtures": f"{rec['fixtures_ok']}/{rec['fixture_count']}", "pin_mutation_ok": pm["ok"],
                      "dynamic": rec["dynamic_classes_all"],
                      "per_file": {k: [v["statement_count"], len(v["dynamic_f1"]), v["format_expressions_f2"],
                                       v["percent_s_sites"], v["grant_naming_dpt_guard"]] for k, v in rec["files"].items()}},
                     indent=1))
    return 0 if rec["ok"] else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
