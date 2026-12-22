# Ingest · Index the shoot

Read `R/brief.md`. Scan sources in numeric order. Write only `R/ingest.tsv` with a header and one row per continuous span.

Use columns `sourceId path inMs outMs tag confidence` separated by tabs. Number files F001, F002 and so on. Use the first displayed video PTS of each file as zero for new Runs. Keep the original clock on resume. Use source-relative integer milliseconds, start inclusive and end exclusive. Choose performance, intro, nonperformance or uncertain. Use high, medium or low confidence. Reserve high-confidence nonperformance for clear tuning, chatter or silence. A sung, unaccompanied or sustained-note opening belongs to the performance, however quiet it is. Mark it intro, or uncertain if you cannot tell. Leave final selection to the coordinator.
