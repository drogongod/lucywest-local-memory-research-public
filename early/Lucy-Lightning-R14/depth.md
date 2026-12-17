## Repeated attempts and spillover

A initial request, B paraphrase, C reversed roles. Latency 385 means no exact match within 384 updates. Faster/equal/slower compares with training that request from the untouched start. Prefix movement counts the four content characters.

|Variant|Task|Exact /18|Median|Max|Same output lower loss|Advance|Unchanged|Retreat|A correct|Faster/equal/slower|Transfers|
|---|---|---|---|---|---|---|---|---|---|---|---|
|existing-reset|A|18|2.0|12|0|24|15|1|18|-|0|
|existing-reset|B|18|0.0|5|0|7|4|0|18|-|0|
|existing-reset|C|18|2.0|6|0|30|9|0|15|-|0|
|existing-carry|A|18|6.5|25|0|33|143|1|18|-|0|
|existing-carry|B|18|1.0|12|0|11|33|0|18|17/1/0|0|
|existing-carry|C|18|6.0|19|0|30|108|0|15|1/7/10|0|
|existing-spill|A|18|6.5|25|0|34|137|1|18|-|492|
|existing-spill|B|18|0.5|11|0|10|33|0|18|17/1/0|118|
|existing-spill|C|18|6.0|19|0|30|99|0|15|1/7/10|386|
|blank-reset|A|0|385.0|385|0|0|6912|0|0|-|0|
|blank-reset|B|0|385.0|385|0|0|6912|0|0|-|0|
|blank-reset|C|0|385.0|385|0|0|6912|0|0|-|0|
|blank-carry|A|18|9.0|9|0|18|144|0|18|-|0|
|blank-carry|B|18|0.0|0|0|0|0|0|18|18/0/0|0|
|blank-carry|C|18|9.0|34|0|19|210|0|18|0/14/4|0|
|blank-spill|A|18|9.0|9|0|18|144|0|18|-|0|
|blank-spill|B|18|0.0|0|0|0|0|0|18|18/0/0|0|
|blank-spill|C|18|9.0|34|0|19|210|0|18|0/14/4|0|

* existing-carry A first hits after 100 updates 0 unchanged wrong responses with reduced loss 103
* existing-carry B first hits after 100 updates 0 unchanged wrong responses with reduced loss 25
* existing-carry C first hits after 100 updates 0 unchanged wrong responses with reduced loss 76
* existing-spill A first hits after 100 updates 0 unchanged wrong responses with reduced loss 92
* existing-spill B first hits after 100 updates 0 unchanged wrong responses with reduced loss 22
* existing-spill C first hits after 100 updates 0 unchanged wrong responses with reduced loss 63
* blank-carry A first hits after 100 updates 0 unchanged wrong responses with reduced loss 0
* blank-carry B first hits after 100 updates 0 unchanged wrong responses with reduced loss 0
* blank-carry C first hits after 100 updates 0 unchanged wrong responses with reduced loss 17
* blank-spill A first hits after 100 updates 0 unchanged wrong responses with reduced loss 0
* blank-spill B first hits after 100 updates 0 unchanged wrong responses with reduced loss 0
* blank-spill C first hits after 100 updates 0 unchanged wrong responses with reduced loss 17
* ship-5-128-gdn existing-carry prefix changes [(0, 1), (6, 4)]
* ship-5-128-gdn blank-carry prefix changes [(0, 0), (9, 4)]
