# BIM Clash Round Tracker

Prepare a coordination meeting by comparing issue registers from two model reviews. Report new, recurring and absent issue IDs. Within recurring issues, show changes in owner, location and recorded status.

From this folder, run:

```sh
python track.py round-1.csv round-2.csv > meeting-report.json
```

| Example issue | Meeting note |
| --- | --- |
| CL-01 | Recurs at L1 East. Its recorded status changed from Open to Reviewed. |
| CL-02 | Absent from the second export. Check the issue history before closing it. |
| CL-03 | Appears for the first time in the second register. |
| CL-04 | Recurs with the same assignment, location and status. |

## Input and interpretation

Normalize both issue exports to UTF-8 CSV with the four columns in the examples. Use a persistent issue or clash-result ID across both rounds. Keep the export scope and filters consistent. Duplicate IDs are rejected. A pair of element IDs alone may identify several distinct intersections.

The comparison reads registers prepared from your coordination workflow. Native project formats and geometric clash detection are outside its scope. An absent issue might reflect a changed filter or a result that was no longer exported. Confirm closure in the coordination system. Both examples are fictional. Requires Python 3.8+.
