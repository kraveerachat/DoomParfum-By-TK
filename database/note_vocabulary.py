"""Checker for files of the form NOTE-VOC-1, the reviewed vocabulary of notes (DPT-PLAN-022 r2, section 4).

Reads one file, and the version before it, and writes a report. It decides nothing, stores nothing and
repairs nothing. No database, network, dataset or real word. The form: NOTE_VOCABULARY.md.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import itertools
import json
from pathlib import Path
import re
import sys
import unicodedata

import scento_etl

FORM = 'NOTE-VOC-1'
CONTRACT = 'DPT-PLAN-022 r2'
LIMIT = 5_000_000
# Exactly the 522 signs of the contract.
SIGNS = frozenset(chr(c) for part in '''0020 0026-0029 002C-0039 0041-005A 0061-007A 00C0-00D6 00D8-00F6 00F8-012F 0131
    0134-013E 0141-0148 014A-017E 0180-01C3 01CD-01F0 01F4-024F 0E01-0E3A 0E40-0E4C 0E4E'''.split()
    for c in range(int(part[:4],16),int(part[-4:],16)+1))
AUDIENCES = ('user_private','shared','public')  # from narrow to wide, as in dpt.access_scopes
KINDS = ('NARROWER','DIFFERENT','OPEN')


class Refused(ValueError):
    pass


# --- Form: every field is there, nothing else is there, every value has its type ---

def need(ok, where, text):
    if not ok:raise Refused(f'{where}: {text}')


def line(value, where):
    need(isinstance(value,str) and len(value)<=500 and not any(unicodedata.category(c)=='Cc' for c in value),where,'one line of text')


def text(value, where):
    line(value,where);need(value.strip(),where,'text must not be empty')


def moment(value, where):
    need(isinstance(value,str) and re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ',value,re.ASCII),where,'time as 2030-01-02T10:00:00Z')
    try:datetime.datetime.strptime(value,'%Y-%m-%dT%H:%M:%SZ')
    except ValueError:raise Refused(f'{where}: no such time')


def number(value, where):
    need(type(value) is int and value>0,where,'whole number from 1')


def flag(value, where):
    need(type(value) is bool,where,'true or false')


def language(value, where):
    need(isinstance(value,str) and re.fullmatch('[a-z]{2,3}',value),where,'language such as en or th')


def one_of(*values):
    return lambda value,where:need(value in values,where,f'one of {values}')


def maybe(kind):
    return lambda value,where:None if value is None else kind(value,where)


def list_of(kind):
    def check_list(value, where):
        need(isinstance(value,list),where,'list')
        for i,item in enumerate(value):kind(item,f'{where}[{i}]')
    return check_list


def table_of(kind):
    def check_table(value, where):
        need(isinstance(value,dict),where,'table')
        for key,item in value.items():text(key,where);kind(item,f'{where}.{key}')
    return check_table


def shape(**fields):
    fields={k.rstrip('_'):v for k,v in fields.items()}
    def check_shape(value, where):
        need(isinstance(value,dict),where,'object')
        need(value.keys()==fields.keys(),where,f'missing {sorted(fields.keys()-value.keys())}, unknown {sorted(value.keys()-fields.keys())}')
        for key,kind in fields.items():kind(value[key],f'{where}.{key}')
    return check_shape


def file_shape(day):
    def past(value, where):
        moment(value,where);need(value[:10]<=day.isoformat(),where,'time after the day of the check')
    use=one_of('allowed','restricted','unknown')
    rights=shape(storage_use=use,display_use=use,audience=one_of(*AUDIENCES),attribution=maybe(text),evidence=maybe(text),
        checked_at=past,review_after=maybe(moment),revoked_at=maybe(moment))
    decision=shape(by=text,time=past,contract=one_of(CONTRACT));second=maybe(shape(by=text,time=past,proof_seen=flag))
    evidence=dict(record=text,place=line,time=past);spoken=dict(word=line,language=language,evidence=list_of(shape(**evidence)),
        use=shape(store=flag,show=one_of(None,*AUDIENCES)))
    proofs={'B1':shape(kind=text,record=text,places=list_of(line),time=past),
        'B2':shape(kind=text,record=text,title=line,edition=line,entry=line,meaning=line,time=past),
        'B3':shape(kind=text,record=text,place=line,time=past)}
    def proof(value, where):
        need(isinstance(value,dict) and isinstance(value.get('kind'),str) and value['kind'] in proofs,where,'proof B1, B2 or B3')
        proofs[value['kind']](value,where)
    relation=shape(kind=one_of(*KINDS),to=number,reason=text,decision=maybe(decision))
    entry=shape(number=number,state=one_of('draft','accepted','withdrawn'),used=flag,
        shown=shape(**spoken,basis=one_of('source','Q1','Q2'),from_=maybe(line)),
        thai=maybe(shape(**spoken,confirmed_by=text,decision=maybe(decision),second=second)),
        aliases=list_of(shape(**spoken,reason=one_of('Q1','Q2','Q3','Q4'),compared_with=line,proofs=list_of(proof),
            signs_against=list_of(shape(**evidence)),statement=maybe(shape(**evidence,kind=line,neither_narrower=flag)),
            confirmed_by=maybe(text),decision=maybe(decision),second=second)),
        relations=list_of(relation),decision=maybe(decision),
        withdrawn=maybe(shape(reason=text,decision=decision,second=second,joined_into=maybe(number))))
    def whole_entry(value, where):
        entry(value,where);need((value['state']=='withdrawn')==(value['withdrawn'] is not None),where,'state and "withdrawn" do not fit')
    side=shape(**{'kind':one_of(*KINDS,'EQUAL'),'from':number,'to':number})
    changes={'entry':shape(kind=text,entry=number,reason=text,decision=decision,second=second,answers=list_of(number)),
        'relation':shape(kind=text,was=side,now=side,reason=text,decision=decision,second=second)}
    def change(value, where):
        need(isinstance(value,dict) and isinstance(value.get('kind'),str) and value['kind'] in changes,where,'change of an entry or a relation')
        changes[value['kind']](value,where)
    return shape(form=one_of(FORM),version=number,contract=one_of(CONTRACT),
        previous=maybe(shape(version=number,sha256=text)),rights=rights,
        people=table_of(shape(name=text,kind=one_of('person','agent'),reads=list_of(language))),
        records=table_of(shape(source=text,key=text,rights=rights)),entries=list_of(whole_entry),changes=list_of(change))


def read(raw, day):
    def no_double(pairs):
        value=dict(pairs);need(len(value)==len(pairs),'file','a field stands twice');return value
    def no_constant(name):raise Refused('file: '+name)
    need(len(raw)<=LIMIT,'file',f'more than {LIMIT} bytes')
    try:
        value=json.loads(raw.decode('utf-8'),object_pairs_hook=no_double,parse_constant=no_constant)
        json.dumps(value,ensure_ascii=False).encode('utf-8')
    except Refused:raise
    except (ValueError,RecursionError) as error:raise Refused(f'file: not readable as JSON in UTF-8 ({type(error).__name__})')
    file_shape(day)(value,'file');return value


# --- Words ---

def same(a, b):
    return scento_etl.normalize(a)==scento_etl.normalize(b)


def spelling(word):
    """What is wrong with the way a word is written."""
    wrong=sorted({f'U+{ord(c):04X}' for c in word if c not in SIGNS});found=[]
    if wrong:found.append('sign not allowed: '+', '.join(wrong))
    if unicodedata.normalize('NFC',word)!=word:found.append('not in the form NFC')
    if not word or word!=word.strip(' ') or '  ' in word:found.append('empty, or a space at an end, or two together')
    return found


def parts(word):
    bare=''.join(c for c in unicodedata.normalize('NFKD',scento_etl.normalize(word)) if not '\u0300'<=c<='\u036f' and c!="'")
    return re.split('[ -]+',bare)


def plurals(word):
    found={word+'s',word+'es'}
    if word.endswith('y'):found.add(word[:-1]+'ies')
    if word.endswith('f'):found.add(word[:-1]+'ves')
    if word.endswith('fe'):found.add(word[:-2]+'ves')
    return found


def q2_form(a, b):
    """Only spaces, hyphen, apostrophe, accent, or singular and plural differ. A candidate, never a decision."""
    near=lambda x,y:x==y or y in plurals(x) or x in plurals(y)
    a,b=parts(a),parts(b)
    return len(a)==len(b) and all(map(near,a,b)) or near(''.join(a),''.join(b))


def stem(word):
    """The same for a word and all its plurals, so that candidates meet in one group."""
    word=word.rstrip('es')
    return word[:-1]+{'i':'y','v':'f'}.get(word[-1:],word[-1:])


def spoken(entry):
    return [('shown',entry['shown'])]+([('thai',entry['thai'])] if entry['thai'] else [])+[('alias',a) for a in entry['aliases']]


# --- The rules ---

class Check:
    def __init__(self, value, day):
        self.value,self.day,self.found=value,day,[]
        self.entries=value['entries'];self.by_number={e['number']:e for e in self.entries}
        self.people,self.records=value['people'],value['records'];self.words=[]
        self.relations={}                       # pair of numbers -> (kind, from, to, the whole relation)
        self.above={}                           # number -> numbers it is narrower than, one step

    def say(self, rule, where, text):
        self.found.append({'rule':rule,'where':where,'text':text})

    def run(self):
        self.all_people();self.all_rights()
        for e in self.entries:self.entry(e)
        self.numbers_and_words();self.all_relations();self.withdrawn_entries()

    # people

    def all_people(self):
        names=[' '.join(p['name'].split()).lower() for p in self.people.values()]
        if len(set(names))!=len(names):self.say('PERSON','people','one name stands twice')

    def is_person(self, key):
        return key in self.people and self.people[key]['kind']=='person'

    def decided(self, decision, where, may_wait=False):
        if decision is None:
            if not may_wait:self.say('PERSON',where,'decision is missing')
        elif not self.is_person(decision['by']):self.say('PERSON',where,'the one who decides is not a named person')

    def seconded(self, decision, second, where, may_wait=False):
        if second is None:
            if not may_wait:self.say('PERSON',where,'second person is missing')
        elif not self.is_person(second['by']) or not second['proof_seen'] or decision and decision['by']==second['by']:
            self.say('PERSON',where,'second must be another named person, no agent, who has seen the proof')

    def reads(self, key, *languages):
        return self.is_person(key) and set(languages)<=set(self.people[key]['reads'])

    # rights: (may be stored, audience as a number, 0 = nobody)

    def all_rights(self):
        for where,r in [('vocabulary',self.value['rights'])]+[('record '+k,v['rights']) for k,v in self.records.items()]:
            if 'allowed' in (r['storage_use'],r['display_use']) and not r['evidence']:self.say('RIGHTS',where,'allowed without evidence')
            if r['display_use']=='allowed' and not r['attribution']:self.say('RIGHTS',where,'display without a credit')

    def level(self, r):
        runs=r['revoked_at'] is None and (r['review_after'] is None or r['review_after'][:10]>self.day.isoformat())
        store=runs and r['storage_use']=='allowed'
        return store,AUDIENCES.index(r['audience'])+1 if store and r['display_use']=='allowed' else 0

    def best(self, names):
        """Each of these records proves alone: the widest permission counts."""
        levels=[self.level(self.records[n]['rights']) for n in names if n in self.records]
        return tuple(map(max,zip(*levels))) if levels else None

    def allowed(self, item, entry):
        """Permission of the vocabulary and of what stands behind the word. None: origin is not clear."""
        if item.get('basis','source')!='source':
            item=self.from_alias(entry)
            if item is None:return None
        needed=[self.level(self.value['rights']),self.best(e['record'] for e in item['evidence'])]
        if item.get('reason')=='Q2':needed.append(self.best(p['record'] for p in item['proofs']))
        if item.get('reason')=='Q4':needed.append(self.best([item['statement']['record']]) if item['statement'] else None)
        return None if None in needed else tuple(map(min,zip(*needed)))

    def rights_of(self, item, role, entry, where):
        allowed=self.allowed(item,entry)
        if allowed is None:return                # the missing origin has its own finding
        store,show=item['use']['store'],item['use']['show']
        self.words.append({'entry':entry['number'],'role':role,'word':item['word'],'use':item['use'],
            'allowed':{'store':allowed[0],'show':AUDIENCES[allowed[1]-1] if allowed[1] else None}})
        if store>allowed[0] or show and (not store or AUDIENCES.index(show)+1>allowed[1]):
            self.say('RIGHTS',where,'the word claims more than the permissions behind it allow')

    # one entry

    def from_alias(self, entry):
        shown=entry['shown']
        return next((a for a in entry['aliases'] if a['word']==shown['from'] and a['reason']==shown['basis']),None)

    def sources(self, item):
        return {self.records[e['record']]['source'] for e in item['evidence'] if e['record'] in self.records}

    def known(self, name, where):
        if name not in self.records:self.say('EVIDENCE',where,'unknown record '+name)
        return name in self.records

    def entry(self, e):
        shown,at,waits=e['shown'],f'entry {e["number"]}',e['state']!='accepted'
        self.decided(e['decision'],at,waits)
        origin=shown
        if shown['basis']=='source':
            if shown['from'] is not None:self.say('REASON',at+' shown','"from" stands beside an own source')
        else:
            origin=self.from_alias(e)
            if shown['evidence'] or origin is None:
                self.say('REASON',at+' shown','another wording names an alias of this entry with the same reason, and no own evidence')
        both=self.sources(origin) if origin else set()
        for role,item in spoken(e):
            where=f'{at} {role} "{item["word"]}"'
            for text in spelling(item['word']):self.say('SIGNS',where,text)
            if role!='shown' or shown['basis']=='source':
                if not item['evidence']:self.say('EVIDENCE',where,'no evidence')
            for one in item['evidence']:
                if self.known(one['record'],where) and not one['place'].strip():self.say('EVIDENCE',where,'evidence without a place')
            if role=='thai':
                self.decided(item['decision'],where,waits);self.seconded(item['decision'],item['second'],where,waits)
                if item['language']!='th' or not self.reads(item['confirmed_by'],'th',shown['language']):
                    self.say('REASON',where,'Thai word without a named person who reads both languages')
            if role=='alias':self.alias(item,shown,both&self.sources(item),where,waits)
            if e['state']!='withdrawn':self.rights_of(item,role,e,where)
        w=e['withdrawn']
        if w:
            self.decided(w['decision'],at);self.seconded(w['decision'],w['second'],at,not e['used'])

    def alias(self, a, shown, both, where, waits):
        reason=a['reason']
        bad=lambda text:self.say('REASON',where,f'{reason}: {text}')
        self.decided(a['decision'],where,waits or reason=='Q1')
        self.seconded(a['decision'],a['second'],where,waits or reason=='Q1')
        if a['compared_with']!=shown['word']:self.say('K2',where,'not compared with the word shown')
        if same(a['word'],shown['word'])!=(reason=='Q1'):bad('Q1 is for the same letters, and only for them')
        if a['signs_against']:bad('there is a sign against it, so it is OPEN or DIFFERENT')
        for name,owner in (('proofs','Q2'),('confirmed_by','Q3'),('statement','Q4')):
            if a[name] and reason!=owner:bad(f'"{name}" belongs to {owner}')
        if reason=='Q2':
            if not q2_form(a['word'],shown['word']):bad('more than a small difference')
            if not a['proofs']:bad('no proof B1, B2 or B3')
            for p in a['proofs']:
                if not self.known(p['record'],where):continue
                if p['kind']=='B2':good=all(p[k].strip() for k in ('title','edition','entry')) and p['meaning'] in ('smell','thing')
                else:
                    places=p['places'] if p['kind']=='B1' else [p['place']];clean={x.strip() for x in places}
                    good='' not in clean and len(clean)>=(2 if p['kind']=='B1' else 1)
                    good=good and self.records[p['record']]['source'] in both
                if not good:bad(f'proof {p["kind"]} is not complete, or its source does not use both words')
        if reason=='Q3' and (a['language']==shown['language'] or not self.reads(a['confirmed_by'],a['language'],shown['language'])):
            bad('needs another language and a named person who reads both')
        if reason=='Q4':
            s=a['statement']
            if s is None:bad('no written statement')
            elif self.known(s['record'],where) and not (s['kind']=='says_same' and s['neither_narrower'] and s['place'].strip()
                    and self.records[s['record']]['source'] in both):
                bad('the source that uses both words has to say that they are the same, and neither is narrower')

    # the whole file

    def numbers_and_words(self):
        if len(self.by_number)!=len(self.entries):self.say('NUMBER','entries','a number stands twice')
        owner={};self.taken={}                  # compared word -> living entry, or numbers of withdrawn entries
        for e in self.entries:
            if e['state']=='withdrawn':
                for _,item in spoken(e):self.taken.setdefault(scento_etl.normalize(item['word']),set()).add(e['number'])
                continue
            exact=[item['word'] for _,item in spoken(e)]
            for word in sorted({w for w in exact if exact.count(w)>1}):self.say('TWICE',f'entry {e["number"]}',f'"{word}" stands twice')
            for key in {scento_etl.normalize(w):w for w in exact}:
                if owner.setdefault(key,e['number'])!=e['number']:
                    self.say('TWICE',f'entry {e["number"]}',f'"{key}" belongs to entry {owner[key]} too')
        self.owner=owner

    def all_relations(self):
        for e in self.entries:
            for r in e['relations']:
                a,b=e['number'],r['to'];where=f'entry {a} {r["kind"]} {b}';pair=frozenset((a,b))
                self.decided(r['decision'],where,e['state']!='accepted')
                if a==b or b not in self.by_number:self.say('K1',where,'a relation leads to another entry of this file')
                elif pair in self.relations:self.say('K1',where,'the two entries have a relation already')
                else:
                    self.relations[pair]=(r['kind'],a,b,r)
                    if r['kind']=='NARROWER':self.above.setdefault(a,set()).add(b)
        self.reach={}
        for start in self.above:
            seen,todo=set(),list(self.above[start])
            while todo:
                n=todo.pop()
                if n not in seen:seen.add(n);todo.extend(self.above.get(n,()))
            self.reach[start]=seen
        for n in sorted(k for k,v in self.reach.items() if k in v):self.say('K3',f'entry {n}','NARROWER runs in a circle')
        for kind,a,b,_ in self.relations.values():
            if kind!='NARROWER' and self.follows(a,b):self.say('K3',f'entry {a} {kind} {b}','NARROWER follows from other relations')

    def follows(self, a, b):
        return b in self.reach.get(a,()) or a in self.reach.get(b,())

    def partners(self, n):
        return {m for pair in self.relations if n in pair for m in pair if m!=n}

    def withdrawn_entries(self):
        heirs=set()                              # (withdrawn entry, entry that takes over)
        for key,numbers in self.taken.items():
            if key in self.owner:heirs|={(n,self.owner[key]) for n in numbers}
        for e in self.entries:
            to=e['withdrawn'] and e['withdrawn']['joined_into']
            if to:
                if to not in self.by_number or self.by_number[to]['state']=='withdrawn':
                    self.say('K5',f'entry {e["number"]}','joined into an entry that is not in use')
                else:heirs.add((e['number'],to))
        for old,new in sorted(heirs):
            if frozenset((old,new)) in self.relations:
                self.say('K4',f'entry {new}',f'takes over from entry {old}, but a relation stands between them')
            for m in sorted(self.partners(old)-{new}):
                if frozenset((new,m)) not in self.relations and not self.follows(new,m):
                    self.say('K6',f'entry {new}',f'takes over from entry {old}, whose relation to entry {m} is not answered')

    def candidates(self):
        groups={}
        for e in self.entries:
            if e['state']=='withdrawn':continue
            for _,item in spoken(e):
                p=parts(item['word'])
                for key in {tuple(map(stem,p)),stem(''.join(p))}:groups.setdefault(key,{})[(e['number'],item['word'])]=None
        pairs={tuple(sorted((a,b))) for g in groups.values() for a,b in itertools.combinations(g,2) if a[0]!=b[0]}
        return [{'words':[a[1],b[1]],'entries':[a[0],b[0]],
            'relation':self.relations.get(frozenset((a[0],b[0])),(None,))[0]} for a,b in sorted(pairs) if q2_form(a[1],b[1])]

    # against the version before

    def compare(self, old):
        """`old` is the checked form of the version before, as a Check whose relations are read."""
        report=[];items={'entry':{},'relation':{}}
        for c in self.value['changes']:
            key=c['entry'] if c['kind']=='entry' else frozenset((c['was']['from'],c['was']['to']))
            if key in items[c['kind']]:self.say('K5','changes','one change is named twice')
            items[c['kind']][key]=c
            self.decided(c['decision'],'changes')
        highest=max(old.by_number,default=0)
        for n in sorted(old.by_number.keys()-self.by_number.keys()):self.say('NUMBER',f'entry {n}','has vanished; an entry is withdrawn, never deleted')
        for e in self.entries:
            n,at=e['number'],f'entry {e["number"]}';before=old.by_number.get(n)
            if before is None:
                report.append({'entry':n,'what':['new']})
                if n<=highest:self.say('NUMBER',at,f'new numbers start after {highest}')
                continue
            what=[k for k in e if k!='relations' and e[k]!=before[k]]
            if what:report.append({'entry':n,'what':what})
            item=items['entry'].pop(n,None);used=e['used'] or before['used']
            renamed=not same(e['shown']['word'],before['shown']['word'])
            back=before['state']=='withdrawn'!=e['state'];gone=e['state']=='withdrawn'!=before['state']
            free=set(what)<={'used'} or before['state']=='draft' or gone and set(what)<={'used','state','withdrawn'}
            if item is None:
                if renamed:self.say('NUMBER',at,'another word under the same number, without a decision')
                elif not free:self.say('K5',at,'changed without a decision that says so')
            elif not what:self.say('K5',at,'a change is named that did not happen')
            elif used or item['second']:self.seconded(item['decision'],item['second'],at)
            if gone and before['used'] and not e['used']:self.seconded(e['withdrawn']['decision'],e['withdrawn']['second'],at)
            if used and not any(same(i['word'],before['shown']['word']) for _,i in spoken(e)):
                self.say('VERSION',at,'a used word is renamed only together with an alias for the old word')
            if back and item and set(item['answers'])!=self.partners(n):
                self.say('K6',at,'comes back without an answer for each of its relations')
        for n in items['entry']:self.say('K5',f'entry {n}','a change is named for an entry that the version before does not have')
        for pair,(kind,a,b,whole) in self.relations.items():
            if pair not in old.relations:report.append({'relation':[kind,a,b],'what':['new']})
            elif line_of(old.relations[pair])==line_of((kind,a,b)) and whole!=old.relations[pair][3]:
                report.append({'relation':[kind,a,b],'what':[k for k in whole if whole[k]!=old.relations[pair][3][k]]})
        for pair,was in old.relations.items():
            now=self.relations.get(pair);item=items['relation'].pop(pair,None);where=f'entries {sorted(pair)}'
            if not pair<=self.by_number.keys():continue
            if now and line_of(now)==line_of(was):
                if item:self.say('K5',where,'a change is named that did not happen')
                continue
            report.append({'relation':list(was[:3]),'what':[now[0] if now else 'ended']})
            if now is None:
                a,b=(self.by_number[n]['withdrawn'] for n in sorted(pair))
                joined=a and a['joined_into']==max(pair) or b and b['joined_into']==min(pair)
                fits=item and joined and item['now']['kind']=='EQUAL' and {item['now']['from'],item['now']['to']}==pair
            else:fits=item and line_of(tuple(item['now'][k] for k in ('kind','from','to')))==line_of(now)
            if not fits or line_of(tuple(item['was'][k] for k in ('kind','from','to')))!=line_of(was):
                self.say('K5',where,'a changed relation needs a decision that names the old and the new one')
            else:self.seconded(item['decision'],item['second'],where)
        for pair in items['relation']:self.say('K5',f'entries {sorted(pair)}','a change is named for a relation that did not exist')
        return report


def line_of(relation):
    """A relation without its text. Only NARROWER has a direction."""
    kind,a,b=relation[:3]
    return (kind,a,b) if kind=='NARROWER' else (kind,*sorted((a,b)))


def link(value, previous, day):
    """The version before, or the reason why the two do not belong together."""
    named=value['previous']
    if value['version']==1:
        need(named is None and previous is None and not value['changes'],'previous','version 1 has no version before and no changes');return None
    need(named is not None and previous is not None,'previous','the version before is needed, in the file and for the check')
    need(hashlib.sha256(previous).hexdigest()==named['sha256'],'previous','SHA-256 of the version before differs')
    old=read(previous,day)
    need(named['version']==old['version']==value['version']-1,'previous','the numbers of the versions do not follow each other')
    old=Check(old,day);old.all_relations();return old


def check(raw, previous=None, day=None):
    day=day or datetime.datetime.now(datetime.timezone.utc).date()
    report={'form':FORM,'contract':CONTRACT,'verdict':'REFUSED','version':None,'entries':None,'sha256':hashlib.sha256(raw).hexdigest(),
        'previous_sha256':None if previous is None else hashlib.sha256(previous).hexdigest(),'day':day.isoformat(),
        'python':sys.version.split()[0],'unicode':unicodedata.unidata_version,'findings':[],'could_be_q2':[],'changes':[],'words':[]}
    try:value=read(raw,day)
    except Refused as error:
        report['findings']=[{'rule':'FORM','where':'file','text':str(error)}];return report
    run=Check(value,day);run.run()
    try:
        old=link(value,previous,day)
        if old:report['changes']=run.compare(old)
    except Refused as error:run.say('VERSION','previous',str(error))
    report.update(version=value['version'],entries={s:sum(e['state']==s for e in value['entries']) for s in ('accepted','draft','withdrawn')},
        findings=run.found,could_be_q2=run.candidates(),words=run.words)
    if not run.found:report['verdict']='PASSED'
    return report


def main(argv=None):
    parser=argparse.ArgumentParser(description='Check one NOTE-VOC-1 file. Nothing is stored, decided or repaired.')
    parser.add_argument('file',type=Path);parser.add_argument('--previous',type=Path,help='the version before, from version 2 on')
    parser.add_argument('--day',type=datetime.date.fromisoformat,help='day for permissions that end (default: today, UTC)')
    parser.add_argument('--report',type=Path,help='new file for the report (default: on the screen)')
    args=parser.parse_args(argv)
    try:
        report=check(args.file.read_bytes(),args.previous and args.previous.read_bytes(),args.day)
        text=json.dumps(report,ensure_ascii=args.report is None,indent=1)+'\n'
        if args.report:
            with args.report.open('x',encoding='utf-8',newline='\n') as out:out.write(text)
        else:print(text,end='')
    except OSError as error:
        print(f'{type(error).__name__}: {error.filename}',file=sys.stderr);return 2
    return 0 if report['verdict']=='PASSED' else 1


if __name__=='__main__':raise SystemExit(main())
