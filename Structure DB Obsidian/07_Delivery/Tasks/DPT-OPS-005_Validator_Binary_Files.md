---
id: DPT-OPS-005
project: DoomParfum By TK
type: planning_task
status: proposed
owner: human-owner
updated: 2026-12-22
planning_pr: 52
implementation_pr: null
tags: [doomparfum, operations, tooling, documentation, planning]
source_of_truth: "../../../DEVELOPMENT_WORKFLOW.md"
---

# DPT-OPS-005: let the documentation validator handle images and fonts (PROPOSED)

## Current Task

- **State:** revision r2 ready for an independent planning review. **The tool is not changed.**
- **Type:** PLANNING, documentation only. Agent: Claude Code. Intake class B.
- **ID check:** no branch, note or PR used DPT-OPS-005 on 2026-12-22.
- **Branch:** `plan/dpt-ops-005-validator-binary-files`, from `main` `de3e1906668012c405116e5b28c156cfe760b57b`. Draft [#52](https://github.com/kraveerachat/DoomParfum-By-TK/pull/52), published at `ab091df20d26e3be75fea8a69b95a1194a74c37a` (r1). r2 is LOCAL_ONLY.
- **Authority:** the Owner's instruction of 2026-12-22 (V1.2 review readiness sprint), part 7. r2: the Owner's instruction of 2026-12-22 (post-PR #46 integration), planning findings.
- **Production mutation:** NO.

| Revision | Change |
|---|---|
| r1, `ab091df` | Images and fonts no longer stop the tool |
| **r2** | **A wrong file type gets its own message**, also when the content is text: r1 let a text file named `.png` pass without a word. **Wrong text encoding no longer ends the run**, in any file the tool reads: r1 still stopped at a Markdown file that was not UTF-8 |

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

1. **Known attachments** (PNG, WebP, JPEG, WOFF, WOFF2, TTF, OTF) are accepted only if the file starts like its type. They are searched for the same secret patterns, byte by byte, and listed in the result.
2. **Name and content disagree:** the message names the file, the expected type and what was found. For example: `File type mismatch: … (name says PNG, content is text)`. The secret search still runs.
3. **Text that is not UTF-8:** one message for each file, with the position of the first wrong byte. **All other checks go on,** for this file and for the rest. This covers Markdown, the data dictionary, the ERD, the decision log and the JSON files.
4. **JSON that cannot be read** because of its encoding gets a message too, and the run goes on.
5. **All existing checks stay as they are:** links, front matter, forbidden file types, secret patterns, receipts, migrations, model parity and the exit code. Every new message is an error, so a run with one is never clean.

SVG is text and is already checked as text.

```diff
diff --git a/database/validate_docs.py b/database/validate_docs.py
index bf2ff54..23ed917 100644
--- a/database/validate_docs.py
+++ b/database/validate_docs.py
@@ -12,6 +12,10 @@ import yaml  # Existing workstation PyYAML; no installer is invoked.

 ROOT=Path(__file__).resolve().parents[1]
 VAULT=ROOT/'Structure DB Obsidian'
+# Binary attachments must start like their type. Every other file must be UTF-8 text.
+SIGNATURES={'PNG':rb'\x89PNG\r\n\x1a\n','WebP':rb'RIFF.{4}WEBP','JPEG':rb'\xff\xd8\xff','WOFF2':rb'wOF2','WOFF':rb'wOFF',
+            'TrueType':rb'\x00\x01\x00\x00','OpenType':rb'OTTO'}
+ATTACHMENTS={'.png':'PNG','.webp':'WebP','.jpg':'JPEG','.jpeg':'JPEG','.woff2':'WOFF2','.woff':'WOFF','.ttf':'TrueType','.otf':'OpenType'}


 def git(*args):
@@ -24,6 +28,34 @@ def changed_paths():
     return sorted(set(changed+untracked))


+def read_text(file,errors):
+    """Read UTF-8 text. A wrong byte is reported once; the remaining checks still run."""
+    try:return file.read_text(encoding='utf-8')
+    except UnicodeDecodeError as exc:
+        message='Not UTF-8 text: %s (first wrong byte at position %d)'%(file.relative_to(ROOT).as_posix(),exc.start)
+        if message not in errors:errors.append(message)
+        return file.read_text(encoding='utf-8',errors='replace')
+
+
+def read_json(file,errors,fallback):
+    try:return json.loads(read_text(file,errors))
+    except ValueError as exc:
+        errors.append('Invalid JSON: %s (%s)'%(file.relative_to(ROOT).as_posix(),exc))
+        return fallback
+
+
+def scannable(name,errors,attachments):
+    """Content for the secret scan. Says so when the name and the content are different file types."""
+    data=(ROOT/name).read_bytes();expected=ATTACHMENTS.get(Path(name).suffix.lower())
+    found=next((kind for kind,start in SIGNATURES.items() if re.match(start,data,re.S)),None)
+    try:data.decode('utf-8');is_text=True
+    except UnicodeDecodeError:is_text=False
+    if not expected and (is_text or not found):return read_text(ROOT/name,errors)
+    if found==expected:attachments.append(name)
+    else:errors.append('File type mismatch: %s (name says %s, content is %s)'%(name,expected or 'text',found or ('text' if is_text else 'unknown binary data')))
+    return data.decode('latin-1')  # byte by byte, so the secret patterns still apply
+
+
 def without_fences(text):
     output=[];fence=None
     for line in text.splitlines():
@@ -42,12 +74,12 @@ def main():
     parser.add_argument('--task',choices=['IMP-P1-01','IMP-P1-02'],default='IMP-P1-01')
     task=parser.parse_args().task
     prefix='scento_' if task=='IMP-P1-02' else ''
-    errors=[];paths=changed_paths();markdown=[p for p in paths if p.endswith('.md')]
+    errors=[];attachments=[];paths=changed_paths();markdown=[p for p in paths if p.endswith('.md')]
     by_name={}
     for file in VAULT.rglob('*.md'):by_name.setdefault(file.stem,[]).append(file)
     frontmatter=0
     for name in markdown:
-        file=ROOT/name;text=file.read_text(encoding='utf-8');body,fence=without_fences(text)
+        file=ROOT/name;text=read_text(file,errors);body,fence=without_fences(text)
         if fence:errors.append(name+': unclosed fence')
         if file.is_relative_to(VAULT):
             if not text.startswith('---\n'):errors.append(name+': no frontmatter');continue
@@ -68,15 +100,15 @@ def main():
             if '<' in target or '...' in target:continue  # literal template placeholders, not project links
             target=unquote(target.split('#')[0])
             if target and not (file.parent/target).resolve().exists():errors.append(name+': missing local link '+target)
-    dictionary=(VAULT/'03_Data/Data_Dictionary_Draft.md').read_text(encoding='utf-8')
+    dictionary=read_text(VAULT/'03_Data/Data_Dictionary_Draft.md',errors)
     expected=set(re.findall(r'^\| `([a-z_]+)` \|',dictionary,re.M))
-    erd=(VAULT/'03_Data/ERD_Draft.md').read_text(encoding='utf-8')
+    erd=read_text(VAULT/'03_Data/ERD_Draft.md',errors)
     erd_names={v.lower() for line in erd.splitlines() if '--' in line and ':' in line for v in re.findall(r'\b[A-Z][A-Z_]+\b',line)}
-    contract=json.loads((ROOT/'database/schema_contract.json').read_text(encoding='utf-8'))
-    inventory=json.loads((ROOT/('database/evidence/'+prefix+'schema_inventory.json')).read_text(encoding='utf-8'))
+    contract=read_json(ROOT/'database/schema_contract.json',errors,{'logical_tables':[]})
+    inventory=read_json(ROOT/('database/evidence/'+prefix+'schema_inventory.json'),errors,{'tables':[],'migrations':[]})
     if expected!=erd_names or expected!=set(contract['logical_tables']) or expected!=set(inventory['tables']) or len(expected)!=47:
         errors.append('ERD/dictionary/SQL manifest/live inventory parity')
-    results=json.loads((ROOT/('database/evidence/'+prefix+'test_results.json')).read_text(encoding='utf-8'))
+    results=read_json(ROOT/('database/evidence/'+prefix+'test_results.json'),errors,{'source_file_sha256':{}})
     for name,digest in results['source_file_sha256'].items():
         if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest:errors.append('Stale test source evidence: '+name)
     for item in inventory['migrations']:
@@ -85,7 +117,7 @@ def main():
         if name.startswith('.local/') or Path(name).suffix.lower() in {'.jsonl','.csv','.dump','.backup','.env'}:
             errors.append('Forbidden publication path: '+name)
         if (ROOT/name).is_file():
-            text=(ROOT/name).read_text(encoding='utf-8')
+            text=scannable(name,errors,attachments)
             for pattern in [r'gh[pousr]_[A-Za-z0-9]{20,}',r'github_pat_[A-Za-z0-9_]{20,}',r'sk-[A-Za-z0-9]{24,}',r'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----']:
                 if re.search(pattern,text):errors.append('Possible secret pattern: '+name)
     receipt='Structure DB Obsidian/08_Operations/Receipts/2026-11-10_201028_DPT-PLAN-001_P1_Planning.md'
@@ -107,7 +139,7 @@ def main():
     # OD approval rows must remain identical in log and planning spec.
     rows=[]
     for name in ['08_Operations/Decision_Log.md','07_Delivery/Planning_PRs/P1_Data_Foundation_Plan.md']:
-        text=(VAULT/name).read_text(encoding='utf-8')
+        text=read_text(VAULT/name,errors)
         rows.append([line for line in text.splitlines() if re.match(r'^\| OD-0[1-6] \|',line) and 'APPROVED' in line])
     if rows[0]!=rows[1] or len(rows[0])!=6:errors.append('Owner decision row parity')
     subprocess.run(['git','diff','--check'],cwd=ROOT,check=True)
@@ -116,7 +148,7 @@ def main():
             'historical_evidence_hashes_unchanged':not any('Historical evidence' in e for e in errors),'errors':errors,
             'published_migrations_and_implementation_receipt_unchanged':not any('migration/receipt changed' in e for e in errors),
             'limits':['No Mermaid rendering','Common secret patterns/path scan only; not a comprehensive security audit','External web URLs not re-fetched by this local link check'],
-            'changed_paths':paths}
+            'attachments_scanned_as_bytes':attachments,'changed_paths':paths}
     print(json.dumps(result,ensure_ascii=False,indent=2))
     if not errors:
         (ROOT/('database/evidence/'+prefix+'documentation_checks.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
```

## Test of the change

Run on 2026-12-22 in a throwaway copy of the local #48 branch at `f10916f01fec86a3374e8ceb678d32fa1b5c8614`, which contains `main` `101df04`. The copy is removed. Author evidence.

| Run on #48 | Result |
|---|---|
| Tool as it is, 44 images left out | 33 messages, all inherited from `main` |
| **Changed tool, nothing left out** | **The same 33 messages in the same order;** 44 attachments searched; 0 secret candidates |

| Group | Cases | Result |
|---|---|---|
| **As before** | Correct Markdown; broken link; token; CSV; changed receipt; changed migration | 6 of 6 |
| **Correct attachments** | WebP; PNG; WOFF2; ending `.PNG`; image with a token added | 5 of 5 |
| **Wrong type** | Unknown data, plain text, text with a token, and an empty file, each named `.png`; PNG named `.webp`, `.txt` and `.md` | 7 of 7, each with the mismatch message |
| **No attachment** | Unknown binary file; text that only begins like a font | 2 of 2 |
| **Wrong encoding** | Markdown with a wrong byte, a broken link and a token; the same with a second faulty file; Markdown in UTF-16; decision log; data dictionary (wrong byte, UTF-16); JSON in UTF-16 | 7 of 7: complete report, and the other faults are still found |
| **Total** | | **27 of 27** |

In a first run, three cases gave more messages than the author had listed. The extra messages were correct results of existing checks, for example "stale evidence" for a changed file. The expected lists were corrected and all cases were run again; the change itself was not altered.

## Limits

- **The result is still not clean.** The 33 inherited messages stay; this change neither solves nor hides them.
- Only the beginning of an attachment is compared. A damaged image with a correct beginning passes.
- A secret inside compressed image data, or visible in the picture, is not found. People still have to look at screenshots.
- `database/evidence/test_results.json` names an older hash of the tool. `main` already reports this as stale; the change adds no message.

**Three older weaknesses, seen during the test and not part of this change.** They need the Owner's word before they are added:

| Weakness | Effect |
|---|---|
| A changed file with non-English letters in its name | **Skipped without a message,** also by the secret search |
| A deleted Markdown file | The tool stops without a report |
| Faulty spacing in an uncommitted change (`git diff --check`) | The tool stops without its own report |

The first one matters most, because nothing shows that a file was left out.

## Scope, acceptance and rollback of the later implementation

- **In:** `database/validate_docs.py` and one test file with the 27 cases above. **Out:** everything else, also the inherited messages.
- **Accepted when:** the 27 cases pass, the result for a branch without attachments is unchanged, and #48 runs without leaving anything out.
- **Review:** ordinary code review by a non-author. **Rollback:** revert one commit.

## Session Register

| Session | Purpose | State | Result | Evidence |
|---|---|---|---|---|
| S1 | Find the cause, test a change outside the repository, write the proposal | CLOSED | Ready for Owner review; Published as Draft #52 | This note |
| S2 | `main` integrated; revision r2 after the Owner's findings | CLOSED | Ready for planning review; LOCAL_ONLY | This note |

Tools: Python and Git. No tool was installed. No separate report: this note is the full record of S1 and S2.

**S2.** Agent: Claude Code (author), 2026-12-22. Starting SHA `ab091df20d26e3be75fea8a69b95a1194a74c37a`. `main` `101df04687d638f8abab24cc23f67588a4722703` merged at `cabfbfb9a7c7f61d751a7c931f9e7225c181d773`; two log files needed a manual merge, and all entries of both sides are kept. The findings came with the Owner's instruction; GitHub shows no review or comment on #52. Checks on the records: `git diff --check` clean; documentation validator 33 diagnostics, all on text that `main` already has, none new; 0 secret candidates; privacy scan of the added lines 0 hits. Not a clean validator result.

## Handoff

1. An independent planning review of r2. None has taken place.
2. Owner decision **VAL1**: accept this plan by merging #52, and say whether the three older weaknesses should be added first.
3. Then one small implementation PR. Until it is merged, each run with left-out images must say so.
