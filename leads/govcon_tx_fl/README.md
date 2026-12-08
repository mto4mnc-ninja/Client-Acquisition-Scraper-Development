# TX/FL GovCon leads (Dec 2026)

Source: USASpending.gov public API (official US Treasury data). Pulled 2026-12-08.

- `q.py` pulls small-business federal contracts ($1M-$30M) with Texas or Florida recipients, FY22-FY26.
- `c.py` keeps service contracts ending 2026-12-08 to 2027-09-30 where the firm has no other large award running later, then pulls each firm's yearly federal obligations.
- `tx_fl_govcon_leads_2026-12.csv` is the hand-picked shortlist of 22 service firms.

Caveats: obligations are not revenue (multi-year awards can be funded up front); DoD data shows up 90 days late, so FY26 may be understated; "ability to pay" is an estimate, not a fact.
