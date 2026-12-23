# HEALTH-02 · Renewal Calendar Lookup

All records are invented for this PlotIQ exercise.

## Request

Check the best way to return one beta agreement review date to the assigned CSM. The request is only for the date, with its source, each time the CSM supplies an account ID.

## Job Statement

Given one authorized account ID, return the matching review date exactly as recorded in the renewal calendar.

## Tool Set

Use the approved renewal calendar excerpt. Staff can look up a row by exact account ID.

## Data Set

| Source and date | Account ID | Account | Date |
| --- | --- | --- | --- |
| RENEWAL-0111 · 2027-01-11 | PLOT-104 | Fennick Gardens Cemetery | 2027-03-15 |

The assigned CSM supplied PLOT-104. It is in their authorized book. The excerpt is the authoritative source for this field and contains one matching record.

## Human Checkpoint

The CSM checks that the returned account ID matches their request. The CS Ops lead owns the lookup. The lookup is read-only and returns no commentary about risk or likelihood to renew.

## Fallback

If there is no unique match or the record is stale, ask the CSM to check the calendar manually before using a date.

## Operating facts

The CS Ops observation log LOOKUP-BASE-0104, dated 2027-01-04, says staff perform about 12 lookups each week and take a median of two staff minutes per lookup. An incorrect answer could put a review on the wrong day. The CSM uses the date internally.
