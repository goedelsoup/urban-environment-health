# Exposure Pathway — actions

- `yidam query 'exposure-pathway -quantified-by-> dose-response'`: which pathways are sized.
- `yidam query 'exposure-pathway -produces-> exposure'`: the dose each pathway delivers.
- `yidam query 'finding -supports-> exposure-pathway'`: the evidence held for each pathway.
- `pathway-consistency` (calculator, declared): checks `leads-to` against `predicts-risk-of`.
- `net-active-travel` (calculator, declared): nets benefit and harm pathways that share a behavioural exposure.
