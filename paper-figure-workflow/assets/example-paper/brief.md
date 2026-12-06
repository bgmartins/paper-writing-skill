# Worked example

A hypothetical water-level sensor records every five minutes. Its baseline
uploads every reading. The adaptive schedule sends a reading once it differs
from the last transmitted value by at least five centimetres or the last
transmission is at least twenty minutes old. Both schedules start with the
same reading and upload at minute zero, outside the comparison window.

The [synthetic readings](data/trace.csv) are sampled at the same times under
both schedules. To reproduce the [upload counts](data/telemetry.csv), process
the readings in time order and update the adaptive schedule's last transmitted
time and value only on each upload. Count uploads in windows open at the left
edge and closed at the right edge, so minute 20 belongs to the first window.
The five windows contain 20 periodic and 11 adaptive uploads. The third
window has four uploads under either rule. The example uses transmission count
as its sole outcome.

| Figure | Placement | Claim | Panels and evidence | Status |
| --- | --- | --- | --- | --- |
| 1 | After the abstract | A change threshold and heartbeat reduce uploads on this trace while the sensor keeps its sampling interval. | (a) Specified rule from the brief. (b) Totals from the CSV. | Schematic and illustrative totals |
| 2 | Results | The difference varies between windows. | Paired upload counts from the CSV. | Illustrative plot |

The caption of each figure carries its claim. The first figure uses a schematic
plus a headline quantity. The second keeps the variation across windows visible.
When changing the synthetic CSV, update the totals in the first figure's
settings and in the manuscript.
