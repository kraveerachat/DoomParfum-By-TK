"""The 27 accepted cases of DPT-OPS-005 for database/validate_docs.py.

Each case runs the tool of this working copy inside a temporary clone of origin/main, so no tracked
file here is touched. Needs Git and PyYAML; no database, Docker or network.
"""
from collections import Counter
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[2]
TOOL='database/validate_docs.py'
VAULT='Structure DB Obsidian/'
ZZ=VAULT+'08_Operations/Test_Evidence/zz'
RECEIPT=VAULT+'08_Operations/Receipts/2026-11-10_201028_DPT-PLAN-001_P1_Planning.md'
TOKEN=b'ghp_'+b'A'*24  # synthetic; assembled so that this file does not match the secret search
WEBP=b'RIFF\x10\x00\x00\x00WEBPVP8L\x90\xff\x00\xfe'
UNKNOWN=b'\x90\xff\x00data'
NOTE=(b'---\nid: X\nproject: p\ntype: t\nstatus: s\nowner: o\nupdated: 2026-12-23\ntags: [a]\n'
      b'source_of_truth: "../../../README.md"\n---\n')
FAULTY=NOTE+b'caf\xe9\n[[No_Such_Note_X]]\n'+TOKEN+b'\n'

ENCODING='Not UTF-8 text: '
MISMATCH='File type mismatch: '
SECRET='Possible secret pattern: '
LINK='unresolved wiki No_Such_Note_X'


def git(*args,cwd):
    return subprocess.run(['git',*args],cwd=cwd,check=True,capture_output=True,text=True).stdout.strip()


class ValidateDocsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temporary=tempfile.TemporaryDirectory(prefix='dpt-validate-docs-')
        cls.addClassCleanup(temporary.cleanup)
        cls.copy=Path(temporary.name)/'repo'
        main=git('rev-parse','origin/main',cwd=ROOT)
        git('clone','-q','--shared','--no-checkout','-c','core.autocrlf=false',str(ROOT),str(cls.copy),cwd=ROOT)
        git('update-ref','refs/remotes/origin/main',main,cwd=cls.copy)
        git('checkout','-q','--detach',main,cwd=cls.copy)
        (cls.copy/TOOL).write_bytes((ROOT/TOOL).read_bytes())
        evidence=cls.copy/VAULT/'08_Operations/Test_Evidence/IMP-WEB-01'
        cls.png=next(evidence.glob('*.png')).read_bytes()
        cls.woff2=next((cls.copy/'web').rglob('*.woff2')).read_bytes()
        cls.base=cls.run_tool()

    @classmethod
    def run_tool(cls):
        done=subprocess.run([sys.executable,TOOL],cwd=cls.copy,capture_output=True,text=True,encoding='utf-8',
                            env=dict(os.environ,PYTHONIOENCODING='utf-8'))
        if not done.stdout.startswith('{'):
            raise AssertionError('The tool stopped without a report: '+(done.stderr.strip().splitlines() or ['?'])[-1])
        report=json.loads(done.stdout)
        if done.returncode!=bool(report['errors']):raise AssertionError('Exit code does not fit the report')
        return report

    def write(self,name,data):
        file=self.copy/name
        if file.exists():self.addCleanup(file.write_bytes,file.read_bytes())
        else:self.addCleanup(file.unlink)
        file.write_bytes(data)

    def compare(self,before,after,expected):
        """Exactly the expected messages are added, and none is lost."""
        old,new=Counter(before['errors']),Counter(after['errors'])
        self.assertEqual([],list((old-new).elements()),'messages lost')
        added=list((new-old).elements())
        for part in expected:
            found=next((message for message in added if part in message),None)
            self.assertIsNotNone(found,f'missing: {part!r} in {added}')
            added.remove(found)
        self.assertEqual([],added,'unexpected messages')

    def check(self,files,*expected):
        for name,data in files.items():self.write(name,data)
        report=self.run_tool()
        self.compare(self.base,report,expected)
        return report

    def check_edit(self,name,correct,wrong,*expected):
        """A wrongly encoded edit gives the messages of the same edit in UTF-8, plus the expected ones."""
        original=(self.copy/name).read_bytes()
        self.write(name,correct(original));before=self.run_tool()
        (self.copy/name).write_bytes(wrong(original))
        self.compare(before,self.run_tool(),expected)

    def check_attachment(self,name,data):
        self.assertEqual([name],self.check({name:data}).get('attachments_scanned_as_bytes'))

    # As before

    def test_01_correct_markdown(self):self.check({ZZ+'.md':NOTE+b'# ok\n'})
    def test_02_broken_link(self):self.check({ZZ+'.md':NOTE+b'[[No_Such_Note_X]]\n'},LINK)
    def test_03_token_in_markdown(self):self.check({ZZ+'.md':NOTE+TOKEN},SECRET)
    def test_04_csv_is_forbidden(self):self.check({ZZ+'.csv':b'a,b\n'},'Forbidden publication path: ')

    def test_05_changed_receipt(self):
        self.check({RECEIPT:(self.copy/RECEIPT).read_bytes()+b'x\n'},'Historical evidence changed: ')

    def test_06_changed_migration(self):
        name='database/migrations/001_identity.sql'
        self.check({name:(self.copy/name).read_bytes()+b'-- x\n'},'Stale test source evidence: '+name,
                   'Stale migration evidence: ','Published migration/receipt changed: ')

    # Correct attachments

    def test_07_webp(self):self.check_attachment(ZZ+'.webp',WEBP)
    def test_08_png(self):self.check_attachment(ZZ+'.png',self.png)
    def test_09_woff2(self):self.check_attachment(ZZ+'.woff2',self.woff2)
    def test_10_upper_case_ending(self):self.check_attachment(ZZ+'.PNG',self.png)
    def test_11_token_in_image(self):self.check({ZZ+'.webp':WEBP+TOKEN},SECRET)

    # Name and content disagree

    def test_12_unknown_data_named_png(self):
        self.check({ZZ+'.png':UNKNOWN},'.png (name says PNG, content is unknown binary data)')

    def test_13_text_named_png(self):self.check({ZZ+'.png':b'plain text\n'},'.png (name says PNG, content is text)')
    def test_14_token_named_png(self):self.check({ZZ+'.png':TOKEN},MISMATCH,SECRET)
    def test_15_empty_png(self):self.check({ZZ+'.png':b''},MISMATCH)
    def test_16_png_named_webp(self):self.check({ZZ+'.webp':self.png},'.webp (name says WebP, content is PNG)')
    def test_17_png_named_txt(self):self.check({ZZ+'.txt':self.png},'.txt (name says text, content is PNG)')

    def test_18_png_named_md(self):
        self.check({ZZ+'.md':self.png},ENCODING,'no frontmatter','.md (name says text, content is PNG)')

    # No attachment

    def test_19_unknown_binary_file(self):self.check({ZZ+'.bin':UNKNOWN},ENCODING)
    def test_20_text_that_begins_like_a_font(self):self.check({ZZ+'.txt':b'OTTO is a name\n'})

    # Wrong encoding: the report is complete and other faults are still found

    def test_21_wrong_byte_link_and_token(self):
        self.check({ZZ+'.md':FAULTY},f'.md (first wrong byte at position {FAULTY.index(0xe9)})',LINK,SECRET)

    def test_22_second_faulty_file(self):
        other=ZZ[:-2]+'zy.txt'
        self.check({ZZ+'.md':FAULTY,other:TOKEN},ENCODING,LINK,SECRET+ZZ+'.md',SECRET+other)

    def test_23_markdown_in_utf16(self):
        self.check({ZZ+'.md':(NOTE+b'# ok\n').decode().encode('utf-16')},ENCODING,'no frontmatter')

    def test_24_wrong_byte_in_decision_log(self):
        self.check_edit(VAULT+'08_Operations/Decision_Log.md',lambda o:o+b'x\n',lambda o:o+b'x\xff\n',ENCODING)

    def test_25_wrong_byte_in_data_dictionary(self):
        self.check_edit(VAULT+'03_Data/Data_Dictionary_Draft.md',lambda o:o+b'x\n',lambda o:o+b'x\xff\n',ENCODING)

    def test_26_data_dictionary_in_utf16(self):
        self.check_edit(VAULT+'03_Data/Data_Dictionary_Draft.md',lambda o:o+b'x\n',
                        lambda o:(o+b'x\n').decode().encode('utf-16'),
                        ENCODING,'no frontmatter','ERD/dictionary/SQL manifest/live inventory parity')

    def test_27_json_in_utf16(self):
        self.check_edit('database/schema_contract.json',lambda o:o.replace(b'{',b'{\n',1),
                        lambda o:o.replace(b'{',b'{\n',1).decode().encode('utf-16'),
                        ENCODING,'Invalid JSON: ','ERD/dictionary/SQL manifest/live inventory parity')


if __name__=='__main__':unittest.main()
