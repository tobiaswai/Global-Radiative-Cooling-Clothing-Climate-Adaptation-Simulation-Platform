# ADR 0020: anchor state features; aggregate acceptance; error attribution

## Frontend (Stage 20)

- The training form offers `regime_informed` only with anchored residual targets and exposes the four `aggregate_*` options. Defaults mirror the backend and are checked by `test_frontend_mirrors.py`.
- Dataset chunk panels show `anchor_format` and poll after `backfill-anchors?include_state=true` until format 2 is complete.
- Model badges show `aggregate`, `prediction`, and `ranking`; uses implied by prediction are outlined.
- The model detail page renders acceptance by use, per-day versus aggregate error, aggregate tables, and regime error breakdowns.
- Atlas creation prefills the model's aggregate exposure rules and warns when the selected atlas rules differ.
- Atlas query values are presented as trusted under aggregate use plus temporal validity.
