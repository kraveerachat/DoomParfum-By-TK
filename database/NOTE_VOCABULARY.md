# Vocabulary file for notes: form `NOTE-VOC-1` and its checker

Task IMP-VOC-01. Rules: DPT-PLAN-022 r2, section 4 (`Structure DB Obsidian/07_Delivery/Planning_PRs/DPT-PLAN-022_Notes_and_Materials_Contract.md`). **If this page and the contract differ, the contract counts.**

The checker reads one file and, from version 2 on, the version before it. It writes a report. **It decides nothing, stores nothing and repairs nothing,** and it needs no database and no network. A passed file is no accepted claim, no permission and no security approval. Who fills the file, and the rights for its words, are not decided yet.

```text
python database/note_vocabulary.py vocabulary-2.json --previous vocabulary-1.json --report report.json
```

| Option | Meaning |
|---|---|
| `--previous` | The version before. Needed from version 2 on |
| `--day 2030-01-10` | Day for permissions that end. Without it: today, UTC |
| `--report` | New file for the report. An existing file is never overwritten. Without it: on the screen |

End code: `0` passed, `1` refused, `2` a file cannot be read or written. **One finding refuses the whole version. The version before stays in use.**

## The file

JSON in UTF-8 without a mark at the start. Every field stands there, also if it is empty (`null`, `[]`). An unknown field is refused. Times: `2030-01-02T10:00:00Z`, not after the day of the check.

Example, everything invented:

```json
{
 "form": "NOTE-VOC-1", "version": 1, "contract": "DPT-PLAN-022 r2", "previous": null,
 "rights": {"storage_use": "allowed", "display_use": "allowed", "audience": "user_private", "attribution": "Toy vocabulary",
  "evidence": "toy permission 1", "checked_at": "2030-01-02T10:00:00Z", "review_after": null, "revoked_at": null},
 "people": {
  "anna": {"name": "Toy Anna", "kind": "person", "reads": ["en"]},
  "bela": {"name": "Toy Bela", "kind": "person", "reads": ["en", "th"]}},
 "records": {
  "R1": {"source": "toy-house", "key": "toy-perfume-1",
   "rights": {"storage_use": "allowed", "display_use": "allowed", "audience": "public", "attribution": "Toy House",
    "evidence": "toy permission 2", "checked_at": "2030-01-02T10:00:00Z", "review_after": null, "revoked_at": null}}},
 "entries": [
  {"number": 1, "state": "accepted", "used": false,
   "shown": {"word": "Toy Rose", "language": "en", "evidence": [{"record": "R1", "place": "list, top", "time": "2030-01-02T10:00:00Z"}],
    "use": {"store": true, "show": "user_private"}, "basis": "source", "from": null},
   "thai": null,
   "aliases": [
    {"word": "Toy Roses", "language": "en", "evidence": [{"record": "R1", "place": "text", "time": "2030-01-02T10:00:00Z"}],
     "use": {"store": true, "show": null}, "reason": "Q2", "compared_with": "Toy Rose",
     "proofs": [{"kind": "B1", "record": "R1", "places": ["list, top", "text"], "time": "2030-01-02T10:00:00Z"}],
     "signs_against": [], "statement": null, "confirmed_by": null,
     "decision": {"by": "anna", "time": "2030-01-02T10:00:00Z", "contract": "DPT-PLAN-022 r2"},
     "second": {"by": "bela", "time": "2030-01-02T10:00:00Z", "proof_seen": true}}],
   "relations": [],
   "decision": {"by": "anna", "time": "2030-01-02T10:00:00Z", "contract": "DPT-PLAN-022 r2"},
   "withdrawn": null},
  {"number": 2, "state": "draft", "used": false,
   "shown": {"word": "Toy Cool Rose", "language": "en", "evidence": [{"record": "R1", "place": "list, heart", "time": "2030-01-02T10:00:00Z"}],
    "use": {"store": true, "show": null}, "basis": "source", "from": null},
   "thai": null, "aliases": [],
   "relations": [{"kind": "NARROWER", "to": 1, "reason": "toy reason", "decision": null}],
   "decision": null, "withdrawn": null}],
 "changes": []
}
```

| Field | Rule |
|---|---|
| `previous` | `null` in version 1, then `{"version": 1, "sha256": "..."}` of the file before, byte for byte |
| `rights` | The words of the database: `allowed`, `restricted`, `unknown`; audience `user_private`, `shared`, `public`. Only `allowed` counts as yes. A permission ends **on** the day of `review_after`, or with any `revoked_at`. `allowed` needs `evidence`, display needs `attribution` |
| `people` | Everybody who decides. `kind` is `person` or `agent`; an agent decides nothing. `reads` counts for Q3 and Thai words. **Real names do not belong into the public repository** |
| `records` | The record is named, its text is not copied |
| `number` | Never used again. A new one is higher than all before |
| `state` | `draft`, `accepted`, `withdrawn`. A draft may still miss its decisions. Nothing else is easier for it |
| `used` | `true` if a list uses the entry. **The checker cannot see the lists; it believes this field** |
| `shown.basis` | `source`: with own evidence, `from` is `null`. `Q1` or `Q2`: another wording of an alias with this reason; `from` names it, `evidence` is empty, and the permission is that of the alias |
| `use` | What may be done with this word. Never more than the permissions behind it. Less is allowed |
| `thai` | `null`, or a word with `confirmed_by`, `decision`, `second`. It counts as the same word in another language (Q3), so it needs two people |
| `reason` | `Q1` needs no decision. `Q2` needs `proofs`, `Q3` `confirmed_by`, `Q4` `statement` |
| `proofs` | `B1`: `record`, two `places`. `B2`: `record`, `title`, `edition`, `entry`, `meaning` (`smell` or `thing`). `B3`: `record`, `place`. All with `kind` and `time` |
| `statement` | `record`, `place`, `time`, `kind` (only `says_same` is enough), `neither_narrower` |
| `relations` | `NARROWER` (this entry is narrower than `to`), `DIFFERENT`, `OPEN`. Each pair stands **once,** in one of the two entries |
| `withdrawn` | `null`, or `reason`, `decision`, `second`, `joined_into` (number of the entry that takes over, or `null`) |
| `changes` | What changed in this version, see below |

`changes` has two kinds of lines:

- `{"kind": "entry", "entry": 1, "reason": ..., "decision": ..., "second": ..., "answers": []}`: an accepted or withdrawn entry was changed, or a word shown was replaced. `answers`: if an entry comes back, the numbers of all entries that it has a relation with.
- `{"kind": "relation", "was": {"kind": "OPEN", "from": 4, "to": 1}, "now": {"kind": "DIFFERENT", "from": 4, "to": 1}, "reason": ..., "decision": ..., "second": ...}`: always two people. `EQUAL` in `now` only if one of the two is `joined_into` the other.

No line is needed for a new entry, a new relation, a changed draft, or for withdrawing (that decision stands in `withdrawn`).

## The findings

| `rule` | Speaks about |
|---|---|
| `FORM` | The file cannot be read, or a field is missing, unknown or wrong. Nothing else is checked then |
| `SIGNS` | A sign outside the 522, not NFC, spaces |
| `NUMBER`, `TWICE` | A number used again or vanished; a word in two entries, drafts included |
| `REASON`, `EVIDENCE` | Q1 to Q4, B1 to B3, a sign against; missing or unknown record |
| `RIGHTS` | V1 to V3 |
| `PERSON` | First or second person |
| `K1` to `K6` | Relations that contradict each other, or changes without a decision |
| `VERSION` | The link to the version before; a used word renamed without an alias for the old one |

The report also holds: SHA-256 of the files, day, version of Python and Unicode, number of entries, `could_be_q2` (pairs for a person to look at), `changes` against the version before, and `words` with the permission that was calculated.

## Limits

- **Singular and plural** are recognized by `s`, `es`, `y/ies`, `f/ves` only, accents by taking the word apart (`é`, not `ø`). Anything else is refused as Q2. In doubt, two notes.
- Whether a proof is true, a place exists, or a person is who the file says: a person has to look.
- The version before is checked for its form only; it was checked when it was new.
- The comparison with the **real database** (T22-05) belongs to U04-MN.
