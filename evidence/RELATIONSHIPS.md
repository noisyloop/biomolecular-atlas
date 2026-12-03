# Cross-disease relationship schema

| Subject type | Predicate | Object type |
|---|---|---|
| Drug | targets | Protein |
| Drug | metabolized_by | Enzyme |
| Variant | associated_with | Disease |
| Gene | encodes | Protein |
| Transcript | transcribed_from | Gene |
| Autoantibody | binds | Antigen |
| Drug | indicated_for | Disease subtype |
| Protein | participates_in | Pathway |

Each edge requires its own source and review status. Do not infer indication from target or causality from association. Preserve direction and context. No integrated graph generated yet.
