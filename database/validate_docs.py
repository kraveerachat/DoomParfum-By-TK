"""Check task Markdown, model parity, evidence freshness and forbidden publication paths."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
import sys
from urllib.parse import unquote

import yaml  # Existing workstation PyYAML; no installer is invoked.

ROOT=Path(__file__).resolve().parents[1]
VAULT=ROOT/'Structure DB Obsidian'
# Binary attachments must start like their type. Every other file must be UTF-8 text.
SIGNATURES={'PNG':rb'\x89PNG\r\n\x1a\n','WebP':rb'RIFF.{4}WEBP','JPEG':rb'\xff\xd8\xff','WOFF2':rb'wOF2','WOFF':rb'wOFF',
            'TrueType':rb'\x00\x01\x00\x00','OpenType':rb'OTTO'}
ATTACHMENTS={'.png':'PNG','.webp':'WebP','.jpg':'JPEG','.jpeg':'JPEG','.woff2':'WOFF2','.woff':'WOFF','.ttf':'TrueType','.otf':'OpenType'}


def git(*args):
    return subprocess.check_output(['git',*args],cwd=ROOT).decode('utf-8').strip()


def changed_paths():
    changed=git('diff','--name-only','origin/main').splitlines()
    untracked=git('ls-files','--others','--exclude-standard').splitlines()
    return sorted(set(changed+untracked))


def read_text(file,errors):
    """Read UTF-8 text. A wrong byte is reported once; the remaining checks still run."""
    try:return file.read_text(encoding='utf-8')
    except UnicodeDecodeError as exc:
        message='Not UTF-8 text: %s (first wrong byte at position %d)'%(file.relative_to(ROOT).as_posix(),exc.start)
        if message not in errors:errors.append(message)
        return file.read_text(encoding='utf-8',errors='replace')


def read_json(file,errors,fallback):
    try:return json.loads(read_text(file,errors))
    except ValueError as exc:
        errors.append('Invalid JSON: %s (%s)'%(file.relative_to(ROOT).as_posix(),exc))
        return fallback


def scannable(name,errors,attachments):
    """Content for the secret scan. Says so when the name and the content are different file types."""
    data=(ROOT/name).read_bytes();expected=ATTACHMENTS.get(Path(name).suffix.lower())
    found=next((kind for kind,start in SIGNATURES.items() if re.match(start,data,re.S)),None)
    try:data.decode('utf-8');is_text=True
    except UnicodeDecodeError:is_text=False
    if not expected and (is_text or not found):return read_text(ROOT/name,errors)
    if found==expected:attachments.append(name)
    else:errors.append('File type mismatch: %s (name says %s, content is %s)'%(name,expected or 'text',found or ('text' if is_text else 'unknown binary data')))
    return data.decode('latin-1')  # byte by byte, so the secret patterns still apply


def without_fences(text):
    output=[];fence=None
    for line in text.splitlines():
        m=re.match(r'^\s*(`{3,}|~{3,})',line)
        if m:
            marker=m.group(1)[0]
            if fence is None:fence=marker
            elif fence==marker:fence=None
            continue
        if fence is None:output.append(line)
    return '\n'.join(output),fence


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--task',choices=['IMP-P1-01','IMP-P1-02'],default='IMP-P1-01')
    task=parser.parse_args().task
    prefix='scento_' if task=='IMP-P1-02' else ''
    errors=[];attachments=[];paths=changed_paths();markdown=[p for p in paths if p.endswith('.md')]
    by_name={}
    for file in VAULT.rglob('*.md'):by_name.setdefault(file.stem,[]).append(file)
    frontmatter=0
    for name in markdown:
        file=ROOT/name;text=read_text(file,errors);body,fence=without_fences(text)
        if fence:errors.append(name+': unclosed fence')
        if file.is_relative_to(VAULT):
            if not text.startswith('---\n'):errors.append(name+': no frontmatter');continue
            try:
                data=yaml.safe_load(text.split('---',2)[1]);frontmatter+=1
                for field in ['id','project','type','status','owner','updated','tags','source_of_truth']:
                    if field not in data:errors.append(name+': missing '+field)
                if not (file.parent/data['source_of_truth']).resolve().exists():errors.append(name+': source_of_truth missing')
            except (KeyError,yaml.YAMLError,TypeError) as exc:errors.append(name+': frontmatter '+str(exc))
        for target in re.findall(r'\[\[([^\]]+)\]\]',body):
            target=target.split('|')[0].split('#')[0]
            if not target or target.startswith('<'):continue
            candidates=by_name.get(Path(target).name,[])
            if not candidates:errors.append(name+': unresolved wiki '+target)
        for target in re.findall(r'(?<!!)\[[^\]]*\]\(([^\n)]+)\)',body):
            target=target.strip().strip('<>')
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',target) or target.startswith('#'):continue
            if '<' in target or '...' in target:continue  # literal template placeholders, not project links
            target=unquote(target.split('#')[0])
            if target and not (file.parent/target).resolve().exists():errors.append(name+': missing local link '+target)
    dictionary=read_text(VAULT/'03_Data/Data_Dictionary_Draft.md',errors)
    expected=set(re.findall(r'^\| `([a-z_]+)` \|',dictionary,re.M))
    erd=read_text(VAULT/'03_Data/ERD_Draft.md',errors)
    erd_names={v.lower() for line in erd.splitlines() if '--' in line and ':' in line for v in re.findall(r'\b[A-Z][A-Z_]+\b',line)}
    contract=read_json(ROOT/'database/schema_contract.json',errors,{'logical_tables':[]})
    inventory=read_json(ROOT/('database/evidence/'+prefix+'schema_inventory.json'),errors,{'tables':[],'migrations':[]})
    if expected!=erd_names or expected!=set(contract['logical_tables']) or expected!=set(inventory['tables']) or len(expected)!=47:
        errors.append('ERD/dictionary/SQL manifest/live inventory parity')
    results=read_json(ROOT/('database/evidence/'+prefix+'test_results.json'),errors,{'source_file_sha256':{}})
    for name,digest in results['source_file_sha256'].items():
        if hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=digest:errors.append('Stale test source evidence: '+name)
    for item in inventory['migrations']:
        if hashlib.sha256((ROOT/'database/migrations'/item['name']).read_bytes()).hexdigest()!=item['sha256']:errors.append('Stale migration evidence: '+item['name'])
    for name in paths:
        if name.startswith('.local/') or Path(name).suffix.lower() in {'.jsonl','.csv','.dump','.backup','.env'}:
            errors.append('Forbidden publication path: '+name)
        if (ROOT/name).is_file():
            text=scannable(name,errors,attachments)
            for pattern in [r'gh[pousr]_[A-Za-z0-9]{20,}',r'github_pat_[A-Za-z0-9_]{20,}',r'sk-[A-Za-z0-9]{24,}',r'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----']:
                if re.search(pattern,text):errors.append('Possible secret pattern: '+name)
    receipt='Structure DB Obsidian/08_Operations/Receipts/2026-11-10_201028_DPT-PLAN-001_P1_Planning.md'
    retained=[receipt,*['Structure DB Obsidian/03_Data/'+v for v in ['P1_Data_Profiling_Findings.md','P1_Source_to_Canonical_Mapping.md','P1_Data_Conflict_Matrix.md']]]
    for name in retained:
        if git('hash-object',name)!=git('rev-parse','origin/main:'+name):errors.append('Historical evidence changed: '+name)
    published_head='3d377e0d78ec3af86e4c6ca03302b633c4ff11a7'
    published=['Structure DB Obsidian/08_Operations/Receipts/2026-11-11_000730_IMP-P1-01_Local_PostgreSQL.md']
    published += [p.relative_to(ROOT).as_posix() for p in sorted((ROOT/'database/migrations').glob('00[1-7]_*.sql'))]
    for name in published:
        if git('hash-object',name)!=git('rev-parse',published_head+':'+name):errors.append('Published migration/receipt changed: '+name)
    if task=='IMP-P1-02':
        # All merged migrations/receipts are immutable for this new task, including 008.
        preserved=[p for p in git('ls-tree','-r','--name-only','origin/main').splitlines()
                   if p.startswith(('database/migrations/','Structure DB Obsidian/08_Operations/Receipts/'))]
        for name in preserved:
            if git('hash-object',name)!=git('rev-parse','origin/main:'+name):
                errors.append('Merged migration/receipt changed: '+name)
    # OD approval rows must remain identical in log and planning spec.
    rows=[]
    for name in ['08_Operations/Decision_Log.md','07_Delivery/Planning_PRs/P1_Data_Foundation_Plan.md']:
        text=read_text(VAULT/name,errors)
        rows.append([line for line in text.splitlines() if re.match(r'^\| OD-0[1-6] \|',line) and 'APPROVED' in line])
    if rows[0]!=rows[1] or len(rows[0])!=6:errors.append('Owner decision row parity')
    subprocess.run(['git','diff','--check'],cwd=ROOT,check=True)
    result={'task':task,'markdown_files':len(markdown),'parsed_frontmatters':frontmatter,'logical_table_parity':len(expected),
            'owner_decisions_unchanged_matching':len(rows[0]),'secret_pattern_candidates':sum('secret pattern' in e for e in errors),
            'historical_evidence_hashes_unchanged':not any('Historical evidence' in e for e in errors),'errors':errors,
            'published_migrations_and_implementation_receipt_unchanged':not any('migration/receipt changed' in e for e in errors),
            'limits':['No Mermaid rendering','Common secret patterns/path scan only; not a comprehensive security audit','External web URLs not re-fetched by this local link check'],
            'attachments_scanned_as_bytes':attachments,'changed_paths':paths}
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if not errors:
        (ROOT/('database/evidence/'+prefix+'documentation_checks.json')).write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    return bool(errors)


if __name__=='__main__':sys.exit(main())
