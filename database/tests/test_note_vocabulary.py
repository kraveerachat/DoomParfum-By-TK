"""Checker for NOTE-VOC-1 files. Every word, person, source and right here is INVENTED."""
import ast
import contextlib
import copy
import datetime
import hashlib
import io
import json
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import unicodedata
import unittest
from unittest import mock

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import note_vocabulary as voc
import scento_etl

DAY=datetime.date(2030,1,10)
AT='2030-01-02T10:00:00Z'
THAI='\u0e17\u0e2d\u0e22\u0e19\u0e49\u0e33'          # an invented word; its last sign changes under NFKC


def ev(record='R1',place='toy list, line 1',time=AT):
    return {'record':record,'place':place,'time':time}


def by(person='anna'):
    return {'by':person,'time':AT,'contract':'DPT-PLAN-022 r2'}


def second(person='bela'):
    return {'by':person,'time':AT,'proof_seen':True}


def rights(**values):
    return {'storage_use':'allowed','display_use':'allowed','audience':'public','attribution':'Toy House',
        'evidence':'toy permission 1','checked_at':AT,'review_after':None,'revoked_at':None,**values}


def word(text,language='en',evidence=None,**values):
    return {'word':text,'language':language,'evidence':[ev()] if evidence is None else evidence,
        'use':{'store':True,'show':'public'},**values}


def alias(text,reason,shown,**values):
    full=reason!='Q1'
    return {**word(text),'reason':reason,'compared_with':shown,'proofs':[],'signs_against':[],'statement':None,
        'confirmed_by':None,'decision':by() if full else None,'second':second() if full else None,**values}


def b1(**values):
    return {'kind':'B1','record':'R1','places':['toy list','toy text'],'time':AT,**values}


def b2(**values):
    return {'kind':'B2','record':'R2','title':'Toy Dictionary','edition':'1','entry':'toy rose','meaning':'smell','time':AT,**values}


def b3(**values):
    return {'kind':'B3','record':'R1','place':'toy page','time':AT,**values}


def says_same(**values):
    return {**ev('R3','toy page'),'kind':'says_same','neither_narrower':True,**values}


def rel(kind,to,**values):
    return {'kind':kind,'to':to,'reason':'toy reason','decision':by(),**values}


def entry(number,text,**values):
    return {'number':number,'state':'accepted','used':False,'shown':{**word(text),'basis':'source','from':None},
        'thai':None,'aliases':[],'relations':[],'decision':by(),'withdrawn':None,**values}


def withdrawn(joined=None,**values):
    return {'reason':'toy reason','decision':by(),'second':second(),'joined_into':joined,**values}


def good():
    return {'form':'NOTE-VOC-1','version':1,'contract':'DPT-PLAN-022 r2','previous':None,'rights':rights(),
        'people':{'anna':{'name':'Toy Anna','kind':'person','reads':['en']},
            'bela':{'name':'Toy Bela','kind':'person','reads':['en','th']},
            'robot':{'name':'Toy Robot','kind':'agent','reads':['en','th']}},
        'records':{'R1':{'source':'toy-house','key':'toy-perfume-1','rights':rights()},
            'R2':{'source':'toy-book','key':'toy-entry-1','rights':rights()},
            'R3':{'source':'toy-house','key':'toy-page-1','rights':rights()}},
        'entries':[
            entry(1,'Toy Rose',
                thai={**word(THAI,'th'),'confirmed_by':'bela','decision':by('bela'),'second':second('anna')},
                aliases=[alias('TOY ROSE','Q1','Toy Rose'),alias('Toy Roses','Q2','Toy Rose',proofs=[b1()]),
                    alias('Toy Bloom','Q4','Toy Rose',statement=says_same())]),
            entry(2,'Toy Mint'),
            entry(3,'Toy Cool Mint',relations=[rel('NARROWER',2)]),
            entry(4,'Toy Amber',state='draft',decision=None,relations=[rel('OPEN',1,decision=None)])],
        'changes':[]}


def raw(value):
    return json.dumps(value,ensure_ascii=False).encode('utf-8')


def after(old,change=None):
    """The next version of a file, with the link to the one before."""
    new=copy.deepcopy(old);new['version']=old['version']+1
    new['previous']={'version':old['version'],'sha256':hashlib.sha256(raw(old)).hexdigest()};new['changes']=[]
    if change:change(new)
    return new


def changed(number,**values):
    return {'kind':'entry','entry':number,'reason':'toy reason','decision':by(),'second':None,'answers':[],**values}


def moved(was,now,**values):
    line=lambda r:dict(zip(('kind','from','to'),r))
    return {'kind':'relation','was':line(was),'now':line(now),'reason':'toy reason','decision':by(),'second':second(),**values}


class Base(unittest.TestCase):
    maxDiff=None

    def rules(self,value,old=None,day=DAY):
        report=voc.check(raw(value),None if old is None else raw(old),day)
        self.assertEqual(report['verdict'],'REFUSED' if report['findings'] else 'PASSED')
        return {f['rule'] for f in report['findings']},report

    def passes(self,value,old=None,day=DAY):
        rules,report=self.rules(value,old,day);self.assertEqual(report['findings'],[]);return report

    def refused(self,rule,change,old=None,day=DAY):
        """One thing is broken, and exactly this rule speaks."""
        value=good() if old is None else after(old)
        change(value)
        rules,report=self.rules(value,old,day)
        self.assertEqual(rules,{rule},report['findings']);return report


class CorrectFile(Base):                                                            # T22-01
    def test_correct_file_passes_and_report_names_version_and_entries(self):
        report=self.passes(good())
        self.assertEqual((report['version'],report['entries']),(1,{'accepted':3,'draft':1,'withdrawn':0}))
        self.assertEqual(report['sha256'],hashlib.sha256(raw(good())).hexdigest())
        self.assertEqual((report['python'],report['unicode'],report['day']),
            (sys.version.split()[0],unicodedata.unidata_version,'2030-01-10'))

    def test_example_of_the_guide_passes(self):
        guide=Path(voc.__file__).with_name('NOTE_VOCABULARY.md').read_text(encoding='utf-8')
        self.passes(json.loads(guide.split('```json\n',1)[1].split('```',1)[0]))

    def test_every_proof_and_every_basis_of_the_word_shown_can_pass(self):
        value=good();first=value['entries'][0]
        for proof in (b1(),b2(),b3()):
            first['aliases'][1]['proofs']=[proof];self.passes(value)
        first['shown'].update(word='Toy rose',evidence=[],basis='Q1',**{'from':'TOY ROSE'})
        for item in first['aliases']:item['compared_with']='Toy rose'
        self.passes(value)
        first['shown'].update(basis='Q2',**{'from':'Toy Roses'});self.passes(value)

    def test_another_language_passes_with_a_reader_of_both(self):
        value=good();value['entries'][0]['thai']=None
        value['entries'][0]['aliases'].append(alias(THAI,'Q3','Toy Rose',language='th',confirmed_by='bela',
            decision=by('bela'),second=second('anna')))
        self.passes(value)

    def test_nfc_thai_word_is_kept_as_written(self):
        self.assertNotEqual(unicodedata.normalize('NFKC',THAI),THAI)
        self.assertIn(THAI,[w['word'] for w in self.passes(good())['words']])


class Form(Base):
    def test_unreadable_files_are_refused(self):
        twice=raw(good()).replace(b'"version": 1',b'"version": 1, "version": 1')
        for bad in (b'',b'[]',b'{',b'\xff',b'\xef\xbb\xbf'+raw(good()),twice,raw(good())+b' '*5_000_000,
                raw(good()).replace(b'"toy reason"',b'"\\ud800"',1),b'['*200000,b'{"version": NaN}',b'{"form": "\\ud800"}'):
            with self.subTest(bad[:12]):
                report=voc.check(bad,None,DAY)
                self.assertEqual((report['verdict'],{f['rule'] for f in report['findings']}),('REFUSED',{'FORM'}))

    def test_missing_unknown_or_wrong_fields_are_refused(self):
        def places(node,path=()):
            if isinstance(node,dict):
                yield path
                for k,v in node.items():yield from places(v,path+(k,))
            elif isinstance(node,list):
                for i,v in enumerate(node):yield from places(v,path+(i,))
        def at(node,path):
            for step in path:node=node[step]
            return node
        free={('people',),('records',)}
        for path in places(good()):
            if path not in free:
                with self.subTest('unknown',path=path):self.refused('FORM',lambda v:at(v,path).update(extra=1))
                for key in at(good(),path):
                    with self.subTest('missing',path=path,key=key):self.refused('FORM',lambda v:at(v,path).pop(key))
            for key in at(good(),path):
                with self.subTest('wrong type',path=path,key=key):self.refused('FORM',lambda v:at(v,path).update({key:3.5}))

    def test_wrong_values_are_refused(self):
        for change in (lambda v:v['entries'][0]['aliases'][1].update(proofs=[3.5]),lambda v:v.update(changes=[3.5]),
                lambda v:v.update(changes=[{**changed(1),'kind':'other'}]),lambda v:v.update(changes=[{**changed(1),'extra':1}]),
                lambda v:v.update(changes=[{**changed(1),'kind':3.5}]),lambda v:v.update(changes=[{}]),
                lambda v:v['entries'][0]['aliases'][1]['proofs'][0].update(kind=[]),
                lambda v:v['people'].update({' ':v['people']['robot']}),
                lambda v:v['entries'][2]['relations'][0].update(reason='t'*501),
                lambda v:v['entries'][1]['shown'].update(language='English'),
                lambda v:v['rights'].update(review_after='2031-1-02T10:00:00Z'),
                lambda v:v['entries'][0]['decision'].update(time='2029-02-30T10:00:00Z'),
                lambda v:v.update(form='NOTE-VOC-2'),lambda v:v.update(contract='DPT-PLAN-022 r1'),
                lambda v:v.update(version=True),lambda v:v.update(version=0),
                lambda v:v['entries'][0].update(state='ready'),
                lambda v:v['entries'][0].update(number=True),
                lambda v:v['entries'][0]['aliases'][0].update(reason='Q5'),
                lambda v:v['entries'][0]['aliases'][1]['proofs'][0].update(kind='B4'),
                lambda v:v['entries'][2]['relations'][0].update(kind='EQUAL'),
                lambda v:v['entries'][2]['relations'][0].update(reason='  '),
                lambda v:v['entries'][2]['relations'][0].update(reason='toy\x07'),
                lambda v:v['entries'][0]['decision'].update(time='2030-01-02'),
                lambda v:v['entries'][0]['decision'].update(time='2030-02-30T10:00:00Z'),
                lambda v:v['entries'][0]['decision'].update(time='2030-01-11T10:00:00Z'),
                lambda v:v['rights'].update(storage_use='yes'),lambda v:v['rights'].update(audience='all')):
            self.refused('FORM',change)


class Words(Base):
    def test_list_of_signs_is_the_one_of_the_contract(self):                         # T22-05, the part for the list
        signs=[chr(c) for c in range(0x110000) if chr(c) in voc.SIGNS];self.assertEqual(len(signs),522)
        text=Path(__file__).resolve().parents[2].joinpath('Structure DB Obsidian','07_Delivery','Planning_PRs',
            'DPT-PLAN-022_Notes_and_Materials_Contract.md').read_text(encoding='utf-8')
        block=text.split('```text\n',1)[1].split('```',1)[0].split()
        written={chr(c) for part in block for c in range(int(part[:4],16),int(part[-4:],16)+1)}
        self.assertEqual(set(signs),written)

    def test_every_sign_outside_the_list_stops_the_entry(self):
        for c in list(range(0x20,0x3000))+[0xFB01,0xFF21,0x1F339]:
            if chr(c) in voc.SIGNS or 0xD800<=c<0xE000:continue
            self.assertTrue(voc.spelling('Toy'+chr(c)+'t'),hex(c))
        self.refused('SIGNS',lambda v:v['entries'][1]['shown'].update(word='Toy_Mint'))

    def test_spaces_and_unicode_form(self):
        for text in (' Toy Mint','Toy Mint ','Toy  Mint','Toy Mi\u0301nt','Toy \u0e01\u0e48\u0e38',''):
            with self.subTest(text):self.refused('SIGNS',lambda v:v['entries'][1]['shown'].update(word=text))

    def test_nfc_speaks_also_if_every_sign_is_allowed(self):
        word='Toy \u0e01\u0e48\u0e38';self.assertTrue(set(word)<=voc.SIGNS)
        self.assertEqual(voc.spelling(word),['not in the form NFC'])

    def test_comparison_is_the_existing_one(self):
        with mock.patch.object(scento_etl,'normalize',return_value='toy') as used:
            voc.check(raw(good()),None,DAY)
        self.assertTrue(used.called)

    def test_word_twice_is_found(self):                                              # T22-02
        twice=lambda change:self.refused('TWICE',change)
        twice(lambda v:v['entries'][1]['shown'].update(word='Toy Rose'))
        twice(lambda v:v['entries'][1]['shown'].update(word='toy ROSE'))
        twice(lambda v:v['entries'][1]['shown'].update(word='Toy Roses'))
        twice(lambda v:v['entries'][1]['aliases'].append(alias('Toy Bloom','Q4','Toy Mint',statement=says_same())))
        twice(lambda v:v['entries'][3]['shown'].update(word='toy rose'))
        twice(lambda v:v['entries'][1].update(thai=copy.deepcopy(v['entries'][0]['thai'])))
        twice(lambda v:v['entries'][0]['aliases'].append(copy.deepcopy(v['entries'][0]['aliases'][0])))
        twice(lambda v:v['entries'][0]['aliases'][0].update(word='Toy Rose'))

    def test_word_twice_in_two_unicode_forms(self):
        def change(v):
            v['entries'][1]['shown']['word']='Toy \u01c6';v['entries'][2]['shown']['word']='Toy d\u017e'
        with mock.patch.object(voc,'SIGNS',voc.SIGNS|{'\u01c6'}):self.refused('TWICE',change)


class Reasons(Base):                                                                 # T22-04
    def a(self,index,**values):return lambda v:v['entries'][0]['aliases'][index].update(values)

    def test_q1_is_checked_by_program(self):
        self.refused('REASON',self.a(1,reason='Q1',proofs=[]))
        self.refused('REASON',self.a(0,reason='Q2',proofs=[b1()],decision=by(),second=second()))

    def test_q2_needs_a_proof_also_with_two_names(self):
        self.refused('REASON',self.a(1,proofs=[]))

    def test_q2_needs_a_place_in_its_proof(self):
        for proof in (b1(places=['toy list','']),b1(places=['toy list']),b1(places=['toy list','toy list']),
                b3(place=''),b2(entry=' '),b2(meaning='colour')):
            with self.subTest(proof):self.refused('REASON',self.a(1,proofs=[proof]))

    def test_proof_b3_comes_from_a_source_that_uses_both(self):
        self.refused('REASON',self.a(1,proofs=[b3(record='R2')]))
        self.refused('REASON',self.a(1,proofs=[b1(record='R2')]))

    def test_one_sign_against_q2_is_enough(self):
        self.refused('REASON',self.a(1,signs_against=[ev()]))

    def test_q2_covers_small_differences_only(self):
        self.refused('REASON',self.a(1,word='Toy Petal'))

    def test_small_differences(self):
        for a,b in (('Toy Cedarwood','Toy cedar wood'),('Toy-Rose','Toy Rose'),("Toy's Rose",'Toys Rose'),('Toy Ros\xe9','Toy Rose'),
                ('Toy Rose','Toy Roses'),('Toy Berry','Toy Berries'),('Toy Leaf','Toy Leaves'),('Toy Box','Toy Boxes'),
                ('Toys Rose','Toy Rose'),('Toy Knife','Toy Knives'),('Toy Cedarwoods','Toy cedar wood')):
            with self.subTest(a):
                self.assertTrue(voc.q2_form(a,b) and voc.q2_form(b,a))
                value=good();value['entries']=[entry(1,a),entry(2,b)];self.assertEqual(len(self.passes(value)['could_be_q2']),1)
        for a,b in (('Toy Pin','Toy Pine'),('Toy Rosa','Toy Rosies'),('Toy Rosa','Toy Rosves'),('Toy Rosab','Toy Rosves'),('Toy Rose','Toy Mint'),('Toy Rose','Toy Rose Water'),
                ('Toy \u0e01\u0e32','Toy \u0e01\u0e48\u0e32')):
            with self.subTest(a):
                self.assertFalse(voc.q2_form(a,b) or voc.q2_form(b,a))
                value=good();value['entries']=[entry(1,a),entry(2,b)];self.assertEqual(self.passes(value)['could_be_q2'],[])

    def test_q3_needs_a_named_reader_of_both(self):
        def q3(**values):
            return lambda v:v['entries'][1]['aliases'].append(alias('\u0e17\u0e2d\u0e22','Q3','Toy Mint',
                **{'language':'th','confirmed_by':'bela',**values}))
        self.passes((lambda v:(q3()(v),v)[1])(good()))
        for values in ({'confirmed_by':None},{'confirmed_by':'anna'},{'confirmed_by':'robot'},{'language':'en'}):
            with self.subTest(values):self.refused('REASON',q3(**values))

    def test_thai_word_needs_a_reader_of_thai(self):
        for person in ('anna','robot'):
            self.refused('REASON',lambda v:v['entries'][0]['thai'].update(confirmed_by=person))
        self.refused('REASON',lambda v:v['entries'][0]['thai'].update(language='en'))

    def test_q4_needs_a_written_statement_of_the_source(self):
        for statement in (None,says_same(kind='word_list'),says_same(neither_narrower=False),says_same(record='R2'),says_same(place='')):
            with self.subTest(statement):self.refused('REASON',self.a(2,statement=statement))

    def test_word_shown_rests_on_a_source_or_on_an_alias_of_q1_or_q2(self):
        shown=lambda **values:lambda v:v['entries'][0]['shown'].update(values)
        self.refused('REASON',shown(basis='Q2',evidence=[],**{'from':'Toy Bloom'}))
        self.refused('REASON',shown(basis='Q1',evidence=[],**{'from':'Toy Roses'}))
        self.refused('REASON',shown(basis='Q1',evidence=[],**{'from':'Toy Gone'}))
        self.refused('REASON',shown(**{'from':'TOY ROSE'}))
        self.refused('REASON',shown(basis='Q1',**{'from':'TOY ROSE'}))
        self.refused('REASON',lambda v:v['entries'][1]['shown'].update(basis='Q1',evidence=[],**{'from':'Toy Gone'}))

    def test_what_belongs_to_another_reason_is_refused(self):
        self.refused('REASON',self.a(0,proofs=[b1()]));self.refused('REASON',self.a(0,confirmed_by='bela'))
        self.refused('REASON',self.a(0,statement=says_same()))

    def test_pair_that_could_be_q2_is_listed_and_not_decided(self):
        value=good();value['entries'][1]['shown']['word']='Toy Cedarwood';value['entries'][3]['shown']['word']='Toy cedar wood'
        report=self.passes(value)
        self.assertEqual(report['could_be_q2'],[{'words':['Toy Cedarwood','Toy cedar wood'],'entries':[2,4],'relation':None}])
        value['entries'][3]['relations'].append(rel('DIFFERENT',2))
        self.assertEqual(self.passes(value)['could_be_q2'][0]['relation'],'DIFFERENT')
        self.assertEqual(self.passes(good())['could_be_q2'],[])
        value['entries'][3].update(state='withdrawn',withdrawn=withdrawn());self.assertEqual(self.passes(value)['could_be_q2'],[])


class Evidence(Base):
    def test_every_word_names_a_known_record(self):
        self.refused('EVIDENCE',lambda v:v['entries'][1]['shown'].update(evidence=[]))
        self.refused('EVIDENCE',lambda v:v['entries'][0]['aliases'][0].update(evidence=[]))
        self.refused('EVIDENCE',lambda v:v['entries'][0]['thai'].update(evidence=[]))
        self.refused('EVIDENCE',lambda v:v['entries'][1]['shown'].update(evidence=[ev('R9')]))
        self.refused('EVIDENCE',lambda v:v['entries'][1]['shown'].update(evidence=[ev(place=' ')]))
        self.refused('EVIDENCE',lambda v:v['entries'][0]['aliases'][1].update(proofs=[b1(),b2(record='R9')]))
        self.refused('EVIDENCE',lambda v:v['entries'][0]['aliases'][2].update(statement=says_same(record='R9')))
        def other_wording(v):
            v['entries'][1]['shown'].update(word='toy mint',basis='Q1',evidence=[],**{'from':'Toy Mint'})
            v['entries'][1]['aliases']=[alias('Toy Mint','Q1','toy mint'),alias('TOY MINT','Q1','toy mint',evidence=[])]
        self.refused('EVIDENCE',other_wording)


class Rights(Base):
    def record(self,name,**values):return lambda v:v['records'][name]['rights'].update(values)

    def use(self,value,text):
        return next(w['allowed'] for w in self.passes(value)['words'] if w['word']==text)

    def test_word_cannot_claim_more_than_record_or_vocabulary_allow(self):           # V1, V3
        for values in ({'storage_use':'restricted'},{'storage_use':'unknown'},{'display_use':'unknown'},{'audience':'shared'},
                {'review_after':'2030-01-10T23:00:00Z'},{'revoked_at':'2030-01-05T00:00:00Z'}):
            with self.subTest(values):
                self.refused('RIGHTS',self.record('R1',**values))
                self.refused('RIGHTS',lambda v:v['rights'].update(values))

    def test_permission_that_still_runs_is_enough(self):
        value=good();self.record('R1',review_after='2030-01-11T00:00:00Z')(value);self.passes(value)
        self.assertEqual(self.rules(value,day=datetime.date(2030,1,11))[0],{'RIGHTS'})

    def test_narrower_statement_passes_and_is_reported(self):
        value=good();self.record('R2',audience='user_private')(value)
        value['entries'][1]['shown'].update(evidence=[ev('R2')],use={'store':True,'show':'user_private'})
        self.assertEqual(self.use(value,'Toy Mint'),{'store':True,'show':'user_private'})
        value['entries'][1]['shown']['use']={'store':False,'show':None};self.passes(value)
        value['entries'][1]['shown']['use']={'store':False,'show':'user_private'}
        self.assertEqual(self.rules(value)[0],{'RIGHTS'})

    def test_storing_alone_is_checked_and_showing_needs_storing(self):
        def change(**claim):
            def inner(v):
                self.record('R2',storage_use='unknown')(v);v['entries'][1]['shown'].update(evidence=[ev('R2')],use=claim)
            return inner
        self.refused('RIGHTS',change(store=True,show=None))
        value=good();change(store=False,show=None)(value);self.assertEqual(self.use(value,'Toy Mint'),{'store':False,'show':None})

    def test_withdrawn_word_needs_no_permission_any_more(self):
        value=good();self.record('R2',storage_use='restricted')(value)
        value['entries'][1]['shown']['evidence']=[ev('R2')];self.assertEqual(self.rules(value)[0],{'RIGHTS'})
        value['entries'][1].update(state='withdrawn',withdrawn=withdrawn());self.passes(value)

    def test_one_valid_permission_is_enough_if_each_record_proves_alone(self):       # V2
        value=good();self.record('R2',storage_use='unknown')(value)
        value['entries'][1]['shown']['evidence']=[ev('R2'),ev('R1')];self.passes(value)

    def test_record_behind_a_proof_or_a_statement_counts_too(self):                  # V2
        def proof(*proofs):
            def change(v):
                self.record('R2',display_use='restricted')(v);v['entries'][0]['aliases'][1]['proofs']=list(proofs)
            return change
        self.refused('RIGHTS',proof(b2()))
        value=good();proof(b2(),b1())(value);self.passes(value)
        self.refused('RIGHTS',self.record('R3',display_use='restricted'))

    def test_word_shown_in_another_wording_has_the_rights_of_its_alias(self):
        def change(v):
            self.record('R2',display_use='restricted')(v);first=v['entries'][0]
            first['aliases'][1].update(proofs=[b2()],use={'store':True,'show':None})
            first['shown'].update(basis='Q2',evidence=[],**{'from':'Toy Roses'})
        self.refused('RIGHTS',change)

    def test_allowed_use_names_its_proof_and_display_its_credit(self):
        self.refused('RIGHTS',self.record('R2',evidence=None));self.refused('RIGHTS',self.record('R2',attribution=None))
        value=good();self.record('R2',evidence=None,attribution=None,storage_use='unknown',display_use='unknown')(value);self.passes(value)


class People(Base):
    def test_second_person(self):
        for index in (1,2):
            for bad in (None,second('anna'),second('robot'),second('nobody'),{**second(),'proof_seen':False}):
                with self.subTest(index=index,bad=bad):
                    self.refused('PERSON',lambda v:v['entries'][0]['aliases'][index].update(second=bad))
        self.refused('PERSON',lambda v:v['entries'][0]['thai'].update(second=None))
        self.refused('PERSON',lambda v:v['entries'][0]['thai'].update(decision=None))

    def test_second_person_is_not_the_first_under_another_key(self):
        self.refused('PERSON',lambda v:v['people'].update(anna2={'name':'toy  ANNA','kind':'person','reads':[]}))

    def test_first_person(self):
        for bad in (None,by('robot'),by('nobody')):
            with self.subTest(bad):
                self.refused('PERSON',lambda v:v['entries'][1].update(decision=bad))
                self.refused('PERSON',lambda v:v['entries'][2]['relations'][0].update(decision=bad))
                self.refused('PERSON',lambda v:v['entries'][0]['aliases'][2].update(decision=bad))

    def test_draft_may_wait_for_its_decisions(self):
        value=good();value['entries'][3]['aliases']=[alias('Toy Ambers','Q2','Toy Amber',proofs=[b1()],decision=None,second=None)]
        self.passes(value);value['entries'][3].update(state='accepted',relations=[])
        self.assertEqual(self.rules(value)[0],{'PERSON'})

    def test_withdrawing_a_used_entry_needs_two(self):
        gone=lambda **values:lambda v:v['entries'][1].update(state='withdrawn',**values)
        value=good();gone(withdrawn=withdrawn(second=None))(value);self.passes(value)
        self.passes(after(good(),gone(withdrawn=withdrawn(second=None))),good())
        self.refused('PERSON',gone(withdrawn=withdrawn(decision=by('robot'))))
        self.refused('PERSON',gone(used=True,withdrawn=withdrawn(second=None)))
        old=good();old['entries'][1]['used']=True
        self.refused('PERSON',gone(used=False,withdrawn=withdrawn(second=None)),old)
        self.passes(after(old,gone(withdrawn=withdrawn())),old)


class Relations(Base):                                                               # T22-03
    def test_numbers_are_unique(self):
        self.refused('NUMBER',lambda v:v['entries'][1].update(number=4,relations=[]) or v['entries'][2].update(relations=[]))

    def test_k1_one_relation_for_a_pair(self):
        for extra in (rel('DIFFERENT',2),rel('NARROWER',2)):
            self.refused('K1',lambda v:v['entries'][2]['relations'].append(extra))
        for extra in (rel('DIFFERENT',3),rel('NARROWER',3)):
            self.refused('K1',lambda v:v['entries'][1]['relations'].append(extra))

    def test_k1_relation_leads_to_another_known_entry(self):
        for to in (3,9):self.refused('K1',lambda v:v['entries'][2].update(relations=[rel('OPEN',to)]))

    def test_k2_alias_is_compared_with_the_word_shown(self):
        self.refused('K2',lambda v:v['entries'][0]['aliases'][2].update(compared_with='Toy Roses'))

    def chain(self,last,at=3,state='accepted'):
        def change(v):
            v['entries'][3].update(shown=entry(4,'Toy Ice Mint')['shown'],relations=[rel('NARROWER',3)])
            v['entries'][at-1]['relations'].append(last)
            if state=='withdrawn':v['entries'][2].update(state='withdrawn',withdrawn=withdrawn())
        return change

    def test_k3_no_circle_and_what_follows_counts(self):
        for state in ('accepted','withdrawn'):
            with self.subTest(state):
                self.refused('K3',self.chain(rel('NARROWER',4),2,state))
                self.refused('K3',self.chain(rel('DIFFERENT',4),2,state))
                self.refused('K3',self.chain(rel('OPEN',2),4,state))
                value=good();self.chain(rel('NARROWER',2),4,state)(value);self.passes(value)

    def gone(self,v,**values):
        v['entries'][3].update(state='withdrawn',withdrawn=withdrawn(**values))

    def test_k4_standing_relation_blocks_an_alias(self):
        def change(v):
            self.gone(v);v['entries'][0]['aliases'].append(alias('Toy Amber','Q4','Toy Rose',statement=says_same()))
        self.refused('K4',change)

    def test_k4_joining_with_a_standing_relation(self):
        self.refused('K4',lambda v:self.gone(v,joined=1))

    def test_joined_entry_points_to_a_living_one(self):
        for to in (4,9):
            self.refused('K5',lambda v:(self.gone(v,joined=to),v['entries'][3].update(relations=[])))
        def to_withdrawn(v):
            self.gone(v,joined=2);v['entries'][3]['relations']=[];v['entries'][1].update(state='withdrawn',withdrawn=withdrawn())
        self.refused('K5',to_withdrawn)

    def test_k6_word_of_a_withdrawn_entry_brings_its_relations_back(self):
        def take(v):
            v['entries'][2].update(state='withdrawn',withdrawn=withdrawn());v['entries'].append(entry(5,'Toy Cool Mint'))
        self.refused('K6',take)
        value=good();take(value);value['entries'][4]['relations']=[rel('DIFFERENT',2)];self.passes(value)
        value['entries'].append(entry(6,'Toy Cold Mint',relations=[rel('NARROWER',2)]))
        value['entries'][4]['relations']=[rel('NARROWER',6)];self.passes(value)

    def test_k6_joined_entry_hands_its_relations_over(self):
        self.refused('K6',lambda v:v['entries'][2].update(state='withdrawn',withdrawn=withdrawn(joined=1)))

    def test_state_and_reason_for_withdrawing_fit(self):
        self.refused('FORM',lambda v:v['entries'][1].update(state='withdrawn'))
        self.refused('FORM',lambda v:v['entries'][1].update(withdrawn=withdrawn()))


class Versions(Base):                                                                # T22-06
    def test_unchanged_next_version_passes(self):
        self.assertEqual(self.passes(after(good()),good())['changes'],[])

    def test_link_to_the_version_before(self):
        self.refused('VERSION',lambda v:v.update(version=3),good())
        self.refused('VERSION',lambda v:v['previous'].update(sha256='0'*64),good())
        self.refused('VERSION',lambda v:v['previous'].update(version=2),good())
        self.refused('VERSION',lambda v:v.update(previous=None),good())
        self.assertEqual(self.rules(after(good()))[0],{'VERSION'})
        self.assertEqual(self.rules(good(),good())[0],{'VERSION'})
        value=good();value['previous']={'version':1,'sha256':'0'*64};self.assertEqual(self.rules(value)[0],{'VERSION'})
        self.assertEqual(self.passes(after(good()),good())['previous_sha256'],hashlib.sha256(raw(good())).hexdigest())
        value=good();value['version']=2;self.assertEqual(self.rules(value)[0],{'VERSION'})
        value=good();value['changes']=[changed(1)];self.assertEqual(self.rules(value)[0],{'VERSION'})

    def test_version_before_has_to_be_readable(self):
        report=voc.check(raw(after(good())),b'{}',DAY)
        self.assertEqual({f['rule'] for f in report['findings']},{'VERSION'})

    def test_entry_cannot_vanish(self):
        self.refused('NUMBER',lambda v:v['entries'].pop(3),good())

    def test_number_cannot_be_used_again(self):
        old=good();old['entries'][1]['number']=7;old['entries'][2]['relations'][0]['to']=7;self.passes(old)
        self.refused('NUMBER',lambda v:v['entries'].append(entry(5,'Toy Sand')),old)
        self.passes(after(old,lambda v:v['entries'].append(entry(8,'Toy Sand'))),old)
        self.refused('NUMBER',lambda v:v['entries'][1]['shown'].update(word='Toy Sand'),old)
        self.refused('NUMBER',lambda v:v['entries'][3]['shown'].update(word='Toy Sand'),old)

    def test_changed_entry_needs_a_decision_and_a_used_one_two_people(self):
        def drop(*lines,used=False):
            def change(v):
                v['entries'][0]['aliases'].pop();v['entries'][0]['used']=used;v['changes']=list(lines)
            return change
        self.refused('K5',drop(),good())
        report=self.passes(after(good(),drop(changed(1))),good())
        self.assertEqual(report['changes'],[{'entry':1,'what':['aliases']}])
        self.refused('PERSON',drop(changed(1),used=True),good())
        old=good();old['entries'][0]['used']=True
        self.refused('PERSON',drop(changed(1)),old)
        self.passes(after(old,drop(changed(1,second=second()),used=True)),old)
        self.refused('PERSON',drop(changed(1,decision=by('robot'))),good())
        self.refused('PERSON',drop(changed(1,second=second('anna'))),good())

    def test_every_other_change_of_a_decided_entry_needs_a_decision(self):
        self.refused('K5',lambda v:v['entries'][1].update(state='draft'),good())
        self.refused('K5',lambda v:(v['entries'][1].update(state='withdrawn',withdrawn=withdrawn()),
            v['entries'][1]['shown'].update(language='th')),good())
        old=good();old['entries'][1].update(state='withdrawn',withdrawn=withdrawn())
        self.refused('K5',lambda v:v['entries'][1]['withdrawn'].update(reason='other toy reason'),old)

    def test_used_word_keeps_its_old_name_as_alias(self):
        old=good();old['entries'][1]['used']=True;old['entries'][1]['aliases']=[alias('Toy Mints','Q2','Toy Mint',proofs=[b1()])]
        def rename(v):
            v['entries'][1]['shown']['word']='Toy Mints';v['entries'][1]['aliases']=[];v['changes']=[changed(2,second=second())]
        self.refused('VERSION',rename,old)
        def keep(v):
            rename(v);v['entries'][1]['aliases']=[alias('Toy Mint','Q2','Toy Mints',proofs=[b1()])]
        self.passes(after(old,keep),old)

    def test_change_that_did_not_happen_is_refused(self):
        self.refused('K5',lambda v:v.update(changes=[changed(1)]),good())
        self.refused('K5',lambda v:v.update(changes=[changed(9)]),good())
        self.refused('K5',lambda v:v.update(changes=[moved(('OPEN',4,1),('OPEN',4,1))]),good())
        self.refused('K5',lambda v:v.update(changes=[moved(('OPEN',1,2),('OPEN',1,2))]),good())
        self.refused('K5',lambda v:(v['entries'][0]['aliases'].pop(),v.update(changes=[changed(1),changed(1)])),good())

    def test_k5_changed_relation_names_the_old_one(self):
        def turn(*lines):
            def change(v):
                v['entries'][3]['relations']=[rel('DIFFERENT',1)];v['changes']=list(lines)
            return change
        line=(('OPEN',4,1),('DIFFERENT',4,1))
        self.refused('K5',turn(),good())
        self.refused('K5',turn(moved(('DIFFERENT',4,1),line[1])),good())
        self.refused('K5',turn(moved(line[0],('NARROWER',4,1))),good())
        self.refused('PERSON',turn(moved(*line,second=None)),good())
        report=self.passes(after(good(),turn(moved(('OPEN',1,4),line[1]))),good())
        self.assertEqual(report['changes'],[{'relation':['OPEN',4,1],'what':['DIFFERENT']}])

    def test_k5_direction_of_narrower_is_part_of_the_relation(self):
        def turn(*lines):
            def change(v):
                v['entries'][2]['relations']=[];v['entries'][1]['relations']=[rel('NARROWER',3)];v['changes']=list(lines)
            return change
        self.refused('K5',turn(),good())
        self.passes(after(good(),turn(moved(('NARROWER',3,2),('NARROWER',2,3)))),good())

    def test_k5_relation_cannot_just_disappear(self):
        self.refused('K5',lambda v:v['entries'][3].update(relations=[]),good())

    def test_k5_two_entries_become_one(self):
        def join(v):
            v['entries'][3].update(state='withdrawn',relations=[],withdrawn=withdrawn(joined=1))
            v['entries'][0]['aliases'].append(alias('Toy Amber','Q4','Toy Rose',statement=says_same()))
            v['changes']=[moved(('OPEN',4,1),('EQUAL',4,1)),changed(1)]
        self.assertIn({'relation':['OPEN',4,1],'what':['ended']},self.passes(after(good(),join),good())['changes'])
        for now in (('OPEN',4,1),('EQUAL',4,2),('EQUAL',2,1)):
            self.refused('K5',lambda v:(join(v),v.update(changes=[moved(('OPEN',4,1),now),changed(1)])),good())
        self.refused('K5',lambda v:(join(v),v.update(changes=[changed(1)])),good())
        def other_way(v):
            v['entries'][0].update(state='withdrawn',withdrawn=withdrawn(joined=4));v['entries'][3]['relations']=[]
            v['changes']=[moved(('OPEN',4,1),('EQUAL',1,4))]
        self.passes(after(good(),other_way),good())
        def elsewhere(v):
            other_way(v);v['entries'][0]['withdrawn']['joined_into']=2
        self.refused('K5',elsewhere,good())
        def not_joined(v):
            join(v);v['entries'][3]['withdrawn']['joined_into']=None
        self.refused('K5',not_joined,good())

    def test_k6_bringing_an_entry_back_answers_its_relations(self):
        old=good();old['entries'][2].update(state='withdrawn',withdrawn=withdrawn())
        def back(*lines):
            return lambda v:(v['entries'][2].update(state='accepted',withdrawn=None),v.update(changes=list(lines)))
        self.refused('K5',back(),old);self.refused('K6',back(changed(3)),old)
        self.passes(after(old,back(changed(3,answers=[2]))),old)

    def test_new_things_are_named(self):
        def grow(v):
            v['entries'].append(entry(5,'Toy Sand',relations=[rel('DIFFERENT',1)]));v['entries'][3].update(state='accepted',decision=by())
            v['entries'][3]['relations'][0]['decision']=by()
        self.assertEqual(self.passes(after(good(),grow),good())['changes'],
            [{'entry':4,'what':['state','decision']},{'entry':5,'what':['new']},{'relation':['OPEN',4,1],'what':['decision']},
                {'relation':['DIFFERENT',5,1],'what':['new']}])


class Program(Base):
    def run_main(self,*args):
        out,err=io.StringIO(),io.StringIO()
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):
            try:code=voc.main([str(a) for a in args])
            except SystemExit as stop:code=stop.code
        self.assertEqual(bool(err.getvalue()),code==2)
        return code,out.getvalue()

    def test_command_writes_a_report_and_changes_no_file(self):
        with tempfile.TemporaryDirectory() as folder:
            one,two,report=(Path(folder)/n for n in ('one.json','two.json','report.json'))
            bad=after(good(),lambda v:v['entries'].pop());one.write_bytes(raw(good()));two.write_bytes(raw(bad))
            self.assertEqual(self.run_main(one,'--day','2030-01-10','--report',report)[0],0)
            self.assertEqual(json.loads(report.read_text(encoding='utf-8'))['verdict'],'PASSED')
            kept=report.read_bytes();self.assertIn(THAI,kept.decode('utf-8'))
            code,text=self.run_main(two,'--previous',one,'--day','2030-01-10');self.assertEqual(code,1)
            self.assertEqual(json.loads(text)['verdict'],'REFUSED');self.assertTrue(text.isascii())
            self.assertEqual(self.run_main(one,'--day','2030-01-10','--report',report)[0],2)
            self.assertEqual(self.run_main(Path(folder)/'none.json')[0],2)
            self.assertEqual(self.run_main(one,'--day','tomorrow')[0],2)
            self.assertEqual((one.read_bytes(),two.read_bytes(),report.read_bytes()),(raw(good()),raw(bad),kept))

    def test_without_a_day_it_is_today(self):
        before=datetime.datetime.now(datetime.timezone.utc).date().isoformat();day=voc.check(b'')['day']
        self.assertIn(day,(before,datetime.datetime.now(datetime.timezone.utc).date().isoformat()))

    def test_no_database_no_network_no_other_program(self):                          # T22-07
        stop=mock.Mock(side_effect=AssertionError('not allowed'))
        with tempfile.TemporaryDirectory() as folder,mock.patch.object(socket,'socket',stop),mock.patch.object(subprocess,'Popen',stop):
            file=Path(folder)/'one.json';file.write_bytes(raw(good()));self.assertEqual(self.run_main(file,'--day','2030-01-10')[0],0)
        tree=ast.parse(Path(voc.__file__).read_text(encoding='utf-8'))
        names={a.name for n in ast.walk(tree) if isinstance(n,ast.Import) for a in n.names}|{
            n.module for n in ast.walk(tree) if isinstance(n,ast.ImportFrom)}
        self.assertEqual(names-{'scento_etl','__future__'},names&{'argparse','datetime','hashlib','itertools','json','pathlib','re','sys','unicodedata'})
        self.assertEqual([n.attr for n in ast.walk(tree) if isinstance(n,ast.Attribute)
            and getattr(n.value,'id','')=='scento_etl' and n.attr!='normalize'],[])

    def test_all_words_of_these_tests_are_invented(self):                            # T22-07
        for item in voc.check(raw(good()),None,DAY)['words']:
            self.assertTrue(item['word'].lower().startswith(('toy','\u0e17\u0e2d\u0e22')),item['word'])


if __name__=='__main__':unittest.main()
