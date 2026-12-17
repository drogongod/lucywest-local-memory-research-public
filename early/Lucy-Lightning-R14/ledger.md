## Fresh reload, exact six-byte responses

|Engine|Policy|Old|Practice|Ask|Free|Swaps|Pairs A|Pairs B|Quartets|Decoy|Null|False null|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|both|start|150|329|34|8|168|0|15|0|203|41|240|
|both|top|150|530|29|4|205|0|8|0|288|5|34|
|both|noise|150|414|27|4|204|2|7|0|306|1|22|
|both|vote|150|402|25|5|190|0|12|0|270|3|43|
|both|cross|150|383|27|6|203|2|11|0|302|5|73|
|both|clear|150|174|21|5|134|0|9|0|171|8|26|
|both|still|150|163|27|6|164|0|4|0|225|7|55|
|both|full|150|71|19|3|90|0|2|0|86|3|63|
|both|erased|150|166|23|4|122|0|2|0|146|3|48|
|both|nogain|150|153|21|3|119|0|4|0|149|11|84|
|mamba|start|73|192|15|4|66|0|5|0|101|21|117|
|mamba|top|73|270|11|1|86|0|2|0|127|4|22|
|mamba|noise|73|224|12|1|93|1|0|0|158|0|11|
|mamba|vote|73|215|12|2|79|0|6|0|118|3|30|
|mamba|cross|73|219|12|3|90|1|5|0|145|3|58|
|mamba|clear|73|87|9|1|55|0|4|0|81|5|8|
|mamba|still|73|76|10|2|61|0|1|0|88|5|38|
|mamba|full|73|42|8|0|45|0|2|0|43|1|14|
|mamba|erased|73|87|12|1|58|0|1|0|62|1|12|
|mamba|nogain|73|71|10|0|45|0|1|0|55|5|41|
|gdn|start|77|137|19|4|102|0|10|0|102|20|123|
|gdn|top|77|260|18|3|119|0|6|0|161|1|12|
|gdn|noise|77|190|15|3|111|1|7|0|148|1|11|
|gdn|vote|77|187|13|3|111|0|6|0|152|0|13|
|gdn|cross|77|164|15|3|113|1|6|0|157|2|15|
|gdn|clear|77|87|12|4|79|0|5|0|90|3|18|
|gdn|still|77|87|17|4|103|0|3|0|137|2|17|
|gdn|full|77|29|11|3|45|0|0|0|43|2|49|
|gdn|erased|77|79|11|3|64|0|1|0|84|2|36|
|gdn|nogain|77|82|11|3|74|0|3|0|94|6|43|

## Same training question before its first and second update

|Arm|Node updates|Matched|Hits 1|Hits 2|Prefix letters 1|Prefix letters 2|Hop sum 1|Hop sum 2|Both correct|Shorter|Longer|
|---|---|---|---|---|---|---|---|---|---|---|---|
|top|18064|1296|318|412|1688|2006|7773|7357|233|50|38|
|noise|18064|1296|270|333|1490|1765|8157|7936|158|67|61|
|vote|18064|1296|289|364|1529|1808|7952|7766|164|56|75|
|cross|18064|1296|285|345|1461|1718|7959|7794|150|57|62|
|clear|18064|1296|196|136|1132|885|8422|8661|41|12|19|
|still|18064|1296|181|103|1026|767|8504|8789|29|11|12|
|full|18064|1296|101|30|675|323|8751|8988|7|4|2|

## Second encounter after failure, full versus zero trace at that encounter

Retries 1195 hits with / without 23 83 rescues 2 harms 62 changed answers 677
prefix means with and without [0.2318 0.5339] higher / lower 20 177
hops means with and without [6.9515 6.8   ] higher / lower 68 2

## Full wins / ties / losses across the 18 matched starts

* vs still practice 2/1/15 singles 2/3/13 pairs 1/15/2
* vs clear practice 1/1/16 singles 6/1/11 pairs 1/10/7
* vs erased practice 0/0/18 singles 2/4/12 pairs 1/15/2
* vs nogain practice 0/3/15 singles 3/3/12 pairs 1/13/4
* vs top practice 0/0/18 singles 3/1/14 pairs 1/13/4
* vs noise practice 0/0/18 singles 4/0/14 pairs 1/10/7
* vs vote practice 0/0/18 singles 3/0/15 pairs 1/10/7
* vs cross practice 0/0/18 singles 3/0/15 pairs 1/7/10
