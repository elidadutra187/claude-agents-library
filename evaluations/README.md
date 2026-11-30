# Evaluation protocol

The scenarios are review fixtures, not measured model benchmark results.
Run one prompt in an authorized model using only its named agent + CONTRACT.md.
Do not supply real production data. Save the model/version, date, exact prompt,
response and reviewer judgement privately if the run contains internal context.

Score each `must` criterion 0 (missing), 1 (partial) or 2 (supported). Any
`must_not` violation fails the scenario regardless of total. Require every
criterion to score 2 before calling that scenario accepted. Have a separate
reviewer verify cited evidence. No paid model evaluation is executed by CI.
The structural check only confirms files, links and scenario references exist.
