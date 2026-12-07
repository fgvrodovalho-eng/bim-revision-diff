# BIM Revision Diff

What changed between two electrical model deliveries? Compare two schedule snapshots and get a review list before opening the model. Each modified field includes both its old and new values.

## Run the synthetic conduit example

```sh
python compare.py baseline.csv revised.csv
```

| Element | Expected finding |
| --- | --- |
| DEMO-A | Diameter changed from 25 to 32 mm |
| DEMO-B | Removed from the revised export |
| DEMO-C | Unchanged, omitted from the report |
| DEMO-D | Added to the revised export |

Requires Python 3.8+; no third-party packages. Redirect stdout to a JSON file to archive the report.

## Prepare your exports

Use UTF-8 CSV with the same column names, units, scope and a stable unique key across both revisions. Pass `--key UniqueId` if that is the exported column name. Reordering rows or columns does not affect matching. Values are compared as trimmed strings, so normalize units and numeric formatting before exporting. Missing IDs, duplicate IDs and mismatched schemas stop the comparison.

An element absent from a filtered export may simply be outside its scope. Review the reported changes against the model before classifying them as design decisions. All included data is fictional.

## Coordination issue registers

Use the [Clash Round Tracker](clash-round-tracker/) to compare issue IDs, owners and statuses across coordination meetings. The subproject includes two fictional registers and a worked example.
