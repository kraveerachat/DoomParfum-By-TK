# Shared READ-1 test cases

Recorded answers of the read contract POST30-READ-1, with the expected result for each. The website is tested against them now, the read service (U06) later. Plan: DPT-PLAN-017 r3. If a file here and the contract differ, the contract is right.

**Everything here is invented.** The origin records look like real ones because the contract demands it. No review and no permission stands behind them. Nothing here may enter `web/src/`, a build or a database.

| File | Content |
|---|---|
| `cases.json` | 70 answers: request, file, size, hash, basis and three separate results |
| `answers/` | One file for each answer, exactly the bytes that would be sent. Do not format them and do not add a line break at the end |
| `catalogue.json` | 24 records and the behaviour cases B-01 to B-12 |

**Three results, never merged:** `contract` is what READ-1 says (`accept`, `refuse`, `not_stated`). `additional_rule` is what this set expects beyond READ-1 (X-15 to X-18 only). `website` is the public result of the website today.

**Basis:** `R`, READ-1 says it. `F`, it follows from two statements of READ-1. `Z`, additional rule of this set. `P17-1`, the Owner's decision on how search compares text.

**Behaviour cases.** `text`: the website's text comparison is tested over the names and houses of the listed records. For B-09 this does not show that a service leaves notes out of the search; that belongs to U06. `complete`: only the description is checked; the behaviour is **not tested here** and belongs to U06. In a step, `cursor_from_step: 1` means: put the `next_cursor` of step 1 into the request. `wait_seconds` counts from the answer that gave this token; it does not add up over the steps. `request_id_is` marks an id that is hidden, absent or malformed on purpose. `released: "none"` means that no record is released.

Test: `web/tests/read-1-cases.test.ts`. A result is never changed to make a test pass.
