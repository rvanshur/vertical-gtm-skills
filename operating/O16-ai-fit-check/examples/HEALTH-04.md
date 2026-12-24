# HEALTH-04 · Conflicting Review Dates

All records are invented for this PlotIQ exercise.

## Request

Decide whether staff can rely on an assisted draft that labels Fennick Gardens Cemetery as due for agreement review within the next 14 days. The current review date is January 11, 2027. The decision requires an authoritative agreement review date. CS Ops has not set which of these two records wins when dates disagree.

## Job Statement

Read the approved sources and give the assigned CSM a review-due flag for one account.

## Tool Set

Read only the CRM and renewal calendar excerpts. The workflow has no rights to correct either source.

## Data Set

| Source and date | Account ID | Recorded agreement review date |
| --- | --- | --- |
| CRM-HEALTH-0111 · 2027-01-11 | PLOT-104, Fennick Gardens Cemetery | 2027-01-18 |
| RENEWAL-0111 · 2027-01-11 | PLOT-104, Fennick Gardens Cemetery | 2027-03-15 |

Both records refer to the same agreement, have the same export date, and are within the assigned CSM's book. The workflow does not have a source precedence rule.

## Human Checkpoint

The assigned CSM owns date verification. They can reconcile the records with the calendar owner and approve the date that staff can use.

## Fallback

Use manual review and hold the review-due flag until the owner confirms the correction.

## Operating facts

The synthetic HEALTH-FLAGS-0104 log from January 4 records about eight checks per week at a median of three staff minutes each. Flagging the wrong date could miss the real review or send the CSM to an account too early.
