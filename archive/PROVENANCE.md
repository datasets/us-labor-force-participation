# Provenance

Retrieved 22 December 2026 with User-Agent `DataHub (+https://datahub.io)`. BLS last changed the files on 4 December 2026, 13:30 UTC (November 2026 figures).

| File here | Source | sha256 |
|---|---|---|
| `ln-data-extract.tsv` | https://download.bls.gov/pub/time.series/ln/ln.data.1.AllData (394 MB): header plus every row of the six series, unedited | `e9f14d1d9cfdac4dd67ed7248369e1d6bea9376a1c30ded33e60ece60793649f` |
| `ln-series-extract.tsv` | https://download.bls.gov/pub/time.series/ln/ln.series: header plus the rows for the six series, unedited | `1000fe37edcce15a2a4fe799b560eecb0dc5c68da4761e7abf61ab3ba6abdea5` |
| `ln.footnote.tsv` | https://download.bls.gov/pub/time.series/ln/ln.footnote (whole file) | `5f3f80ca31c5d72b52bd1212871c4b4d52ab5a5db3236399e58475b91f17ad4d` |

## Why the bulk files and not the API

https://api.bls.gov/robots.txt says `User-agent: *` / `Disallow: /`, so the API was not called. https://download.bls.gov/robots.txt does not exist (404), and that host is where BLS offers its bulk files. The six series sit in the first 5 MB of the big file, so the build script stops reading there.

## Terms

BLS copyright information, https://www.bls.gov/opub/copyright-information.htm: "The Bureau of Labor Statistics (BLS) is a Federal government agency and everything that we publish, both in hard copy and electronically, is in the public domain, except for previously copyrighted photographs and illustrations. You are free to use our public domain material without specific permission, although we do ask that you cite the Bureau of Labor Statistics as the source."

BLS developer terms, https://www.bls.gov/developers/termsOfService.htm, ask users to state: "BLS.gov cannot vouch for the data or analyses derived from these data after the data have been retrieved from BLS.gov." The README carries that sentence.
