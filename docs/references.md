# From an observed figure to a new use

Find a source by feature or ID with `python3 scripts/find.py --reference "attention"`. The [register](../knowledge/references.json) preserves the audit author's transcription, including their lesson and caution. A separate `publication_view` records an actual public page inspection, a document digest and qualitative composition observations. The apparent hierarchy, color roles and grouping are interpretations. Font metrics and identity with the original uploaded crop remain unverified.

## Locate a figure

Run these commands from the repository root. The resolver uses local metadata and performs no download.

```sh
python3 scripts/references.py user-ref-04
python3 scripts/references.py user-ref-10
```

* `public_pdf` gives a PDF page URL, figure locator and SHA-256 of the inspected document. If the public file has changed, inspect the new version and record the difference.
* `audit_only` gives the earlier record and original filename. Leave the source marked unseen until an authorized copy is available.
* `private_file` requires an explicit external map to a local file you have permission to inspect. The command prints its resolved path locally. Keep the map, command output and files outside the repository. Include only authorized files, with no credentials.

A map is a JSON object such as `{"user-ref-10":"assets/example.webp"}`. Relative filenames resolve beside the map. Supply its path with `python3 scripts/references.py user-ref-10 --private-map "$MAP"`. A missing mapping or file fails even when a paper URL exists. This prevents silently substituting another version for a requested original. A successful lookup confirms only that the file exists. Open the actual image and compare the locator and content before claiming inspection. Permission to read does not confer redistribution rights.

## Reuse a relationship

Start with the object the reader cannot follow. For instance, [reference 04](https://arxiv.org/pdf/2610.31818#page=2) shows both a selective enlargement and a correspondence between columns and sparse maps. These support different choices in [components](../knowledge/components.json). A nested view needs a known source extent. A paired map needs a verified index mapping. Either may be inappropriate when those inputs are missing.

The [adaptation ledger](../knowledge/adaptations.json) records the transfer decision and its limits for each recipe version and reference. Compare the two uses of reference 02. One aligns input and output pixels, the other aligns operator coefficients. Neither defines the original figure. Add a new application to the ledger and retain the source observation. Local review and owner acceptance are recorded separately.

## Expanded visual readings

Search [the figure atlas](atlas.md) separately with `python3 scripts/find.py --layer atlas --query "confidence"`. The [inspection records](../knowledge/inspections.json) distinguish observation from adaptation and preserve uncertain audit matches. A new paper inspection does not establish identity with a missing upload.
