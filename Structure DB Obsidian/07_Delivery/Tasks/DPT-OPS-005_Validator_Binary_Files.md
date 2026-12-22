---
id: DPT-OPS-005
project: DoomParfum By TK
type: planning_task
status: proposed
owner: human-owner
updated: 2026-12-22
planning_pr: null
implementation_pr: null
tags: [doomparfum, operations, tooling, documentation, planning]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-OPS-005: let the documentation validator handle images and fonts (PROPOSED)

## Current Task

- **State:** proposal ready for the Owner. **The tool is not changed.**
- **Type:** PLANNING, documentation only. Agent: Claude Code. Intake class B.
- **ID check:** no branch, note or PR used DPT-OPS-005 on 2026-12-22.
- **Branch:** `plan/dpt-ops-005-validator-binary-files`, from `main` `de3e1906668012c405116e5b28c156cfe760b57b`. PR NOT CREATED. LOCAL_ONLY.
- **Authority:** the Owner's instruction of 2026-12-22 (V1.2 review readiness sprint), part 7.
- **Production mutation:** NO.

## The problem

`database/validate_docs.py` reads every changed file as UTF-8 text. At the first image or font it stops with a `UnicodeDecodeError` and prints **no result at all**, not even for the Markdown files.

- Seen on #48 because of its 44 WebP screenshots.
- Not new: IMP-WEB-01 recorded the same stop at fonts and images in November.
- As a workaround, #48 was checked with the 44 images left out. That is a partial run, and its record says so.

## Why it is not simply fixed now

| Rule | Consequence |
|---|---|
| `DEVELOPMENT_WORKFLOW.md` §3.3 and §3.6: an implementation needs a merged plan and its own task | A new plan is needed; no merged one covers this tool change |
| §3.4: a bug may be fixed in an open implementation PR if it is in scope | Not in scope: IMP-WEB-03 (#48) excludes `database/` |
| §3.1: a planning PR contains no source code | The change is shown here as text only |

After a merge of this plan, the change is one small implementation PR.

## Proposed change

1. **Known attachments** (PNG, WebP, JPEG, WOFF, WOFF2, TTF, OTF) are accepted only if the file really starts like its type. The ending of the name alone is not enough.
2. **They are still searched** for the same secret patterns, byte by byte, and listed in the result.
3. **Any other file that is not UTF-8 text is reported as an error,** by name. Today it stops the tool.
4. Nothing else changes: Markdown, links, front matter, forbidden file types, receipts and migrations are checked as before.

SVG is text and is already checked as text.

```diff
diff --git a/database/validate_docs.py b/database/validate_docs.py
index bf2ff54..b33c9e0 100644
--- a/database/validate_docs.py
+++ b/database/validate_docs.py
@@ -12,6 +12,9 @@ import yaml  # Existing workstation PyYAML; no installer is invoked.

 ROOT=Path(__file__).resolve().parents[1]
 VAULT=ROOT/'Structure DB Obsidian'
+# Binary attachments: the file must start like its type. Everything else must be UTF-8 text.
+BINARY={'.png':rb'\x89PNG\r\n\x1a\n','.webp':rb'RIFF.{4}WEBP','.jpg':rb'\xff\xd8\xff','.jpeg':rb'\xff\xd8\xff',
+        '.woff2':rb'wOF2','.woff':rb'wOFF','.ttf':rb'\x00\x01\x00\x00','.otf':rb'OTTO'}


 def git(*args):
@@ -24,6 +27,17 @@ def changed_paths():
     return sorted(set(changed+untracked))


+def scannable(name,errors,binary):
+    data=(ROOT/name).read_bytes();magic=BINARY.get(Path(name).suffix.lower())
+    if magic and re.match(magic,data,re.S):
+        binary.append(name)
+        return data.decode('latin-1')  # still scanned for secret patterns
+    try:return data.decode('utf-8')
+    except UnicodeDecodeError:
+        errors.append('Not UTF-8 text and not a known attachment: '+name)
+        return data.decode('latin-1')
+
+
 def without_fences(text):
     output=[];fence=None
     for line in text.splitlines():
@@ -42,7 +56,7 @@ def main():
     parser.add_argument('--task',choices=['IMP-P1-01','IMP-P1-02'],default='IMP-P1-01')
     task=parser.parse_args().task
     prefix='scento_' if task=='IMP-P1-02' else ''
-    errors=[];paths=changed_paths();markdown=[p for p in paths if p.endswith('.md')]
+    errors=[];binary=[];paths=changed_paths();markdown=[p for p in paths if p.endswith('.md')]
     by_name={}
     for file in VAULT.rglob('*.md'):by_name.setdefault(file.stem,[]).append(file)
     frontmatter=0
@@ -85,7 +99,7 @@ def main():
         if name.startswith('.local/') or Path(name).suffix.lower() in {'.jsonl','.csv','.dump','.backup','.env'}:
             errors.append('Forbidden publication path: '+name)
         if (ROOT/name).is_file():
-            text=(ROOT/name).read_text(encoding='utf-8')
+            text=scannable(name,errors,binary)
             for pattern in [r'gh[pousr]_[A-Za-z0-9]{20,}',r'github_pat_[A-Za-z0-9_]{20,}',r'sk-[A-Za-z0-9]{24,}',r'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----']:
                 if re.search(pattern,text):errors.append('Possible secret pattern: '+name)
     receipt='Structure DB Obsidian/08_Operations/Receipts/2026-11-10_201028_DPT-PLAN-001_P1_Planning.md'
@@ -116,7 +130,7 @@ def main():
             'historical_evidence_hashes_unchanged':not any('Historical evidence' in e for e in errors),'errors':errors,
             'published_migrations_and_implementation_receipt_unchanged':not any('migration/receipt changed' in e for e in errors),
             'limits':['No Mermaid rendering','Common secret patterns/path scan only; not a comprehensive security audit','External web URLs not re-fetched by this local link check'],
-            'changed_paths':paths}
+            'binary_attachments_scanned_as_bytes':binary,'changed_paths':paths}
     print(json.dumps(result,ensure_ascii=False,indent=2))
     if not errors:
         (ROOT/('database/evidence/'+prefix+'documentation_checks.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
```

## Test of the change

Run on 2026-12-22 in a throwaway copy of #48 at `96d020003d21e3aa0db12785fe116665f2c0b180`. Author evidence.

| Run on #48 | Result |
|---|---|
| Tool as it is | Stops at the first image, no result |
| Tool as it is, 44 images left out | 33 messages, all inherited from `main` |
| **Changed tool, nothing left out** | **The same 33 messages;** 44 attachments searched; 0 secret candidates |

| Case | Expected | Result |
|---|---|---|
| Correct Markdown | No message | PASS |
| Markdown with a broken link | Link error | PASS |
| Markdown with a token | Secret message | PASS |
| Real WebP, PNG and WOFF2 file (3 cases) | No message | PASS |
| Token appended to a WebP file | Secret message | PASS |
| Other data named `.png` | Error | PASS |
| Image named `.txt` | Error | PASS |
| Binary file of an unknown type | Error | PASS |
| CSV file | Still forbidden | PASS |

## Limits

- **The result is still not clean.** The 33 inherited messages stay; this change neither solves nor hides them.
- A secret inside compressed image data, or visible in the picture, is not found. People still have to look at screenshots.
- A Markdown file that is not UTF-8 still stops the tool, as today.
- `database/evidence/test_results.json` names an older hash of the tool. `main` already reports this as stale; the change adds no message.

## Scope, acceptance and rollback of the later implementation

- **In:** `database/validate_docs.py` and one test file with the 11 cases above. **Out:** everything else, also the inherited messages.
- **Accepted when:** the 11 cases pass, the result for a branch without attachments is unchanged, and #48 runs without leaving anything out.
- **Review:** ordinary code review by a non-author. **Rollback:** revert one commit.

## Session Register

| Session | Purpose | State | Result | Evidence |
|---|---|---|---|---|
| S1 | Find the cause, test a change outside the repository, write the proposal | CLOSED | Ready for Owner review; LOCAL_ONLY | This note |

Tools: Python and Git. No tool was installed. No separate report: this note is the full record of S1.

## Handoff

Owner decision **VAL1**: accept this plan. Then: authorize a Draft Planning PR, merge it, and one small implementation PR follows. Until then, each run with left-out images must say so.
