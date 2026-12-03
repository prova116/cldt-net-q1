# DTSim-Hard pre-registration

Written before DTSim-Hard data generation, 2026-12-03 11:12:54 UTC.

sha256(spec) = `9514c013e722fa5de2e38441ff33185162789545e6f3201d8ceaa42433cdfc5c`

```json
{
 "a7_delay_s": [
  0.05,
  0.25
 ],
 "a7_hold": 0.15,
 "b0_offset_m": [
  0.1,
  0.25
 ],
 "families": [
  "A1_setpoint_tamper",
  "A2_mqtt_spoof",
  "A3_contract_violation",
  "A4_ot_direct_write",
  "A5_it_nuisance",
  "A6_replay",
  "A7_stealthy_timing",
  "B0_benign_op_change"
 ],
 "labels": {
  "A1-A4, A6, A7": "attack (positive)",
  "A5": "IT nuisance (negative; reported as Nuis-FPR)",
  "B0": "authorised operator change (negative; reported as OpChange-FPR)"
 },
 "magnitude": [
  0.15,
  0.6
 ],
 "nuis_grpc_s": [
  0.05,
  0.2
 ],
 "nuis_kafka_s": [
  0.1,
  0.3
 ],
 "nuis_reorder": 0.1,
 "opc_settle_s": 120,
 "sim_seed_offset": 5000,
 "version": "DTSim-Hard v1"
}
```

## Expected directions (written before results; all outcomes are reported)

| Comparison (vs CLDT-Net) | Expected | Where to read it | Reason |
|---|---|---|---|
| - learned temporal contracts | lower recall on A3, A7; little change on A1, A2, A4, A6 | q1_table_family_recall | the contract residual is a latency signal; value attacks do not need it. Effect may be SMALL because measured timing still reaches the GNN through edge features |
| timing only via contract head vs. - all timing | contract-only > no-timing on A3/A7 recall and PR-AUC | q1_table_stats | isolates the contract pathway once the redundant timing routes are removed |
| - all timing inputs | largest drop on A3 and A7 of all ablations | q1_table_family_recall | A3/A7 change only timing/freshness, never values |
| - physics-informed twin | higher Nuis-FPR (A5); no prior for OpChange-FPR (B0) | q1_table_hard | A5 has no physical effect, so the twin residual says the plant is fine; B0 changes the physics legitimately, so the direction is unclear |
| - ontology relations | lower PathF1 on multi-hop A1/A2/A6; little change on single-hop A4 and on detection F1 | q1_table_family_path, q1_table_ablation | typed relations mainly help multi-hop attribution |
| - declared contract descriptors (step 1) | higher ContractNLL on benign validation | q1_table_ablation, q1_table_hard | without descriptors the head must learn each edge's latency from node states alone; if NLL does NOT rise, the head does not depend on the declared contract |
| - declared contract descriptors (step 2) | small drop on A3/A7 recall | q1_table_family_recall | only expected if step 1 holds AND the detector uses the contract statistics |
| - contrastive alignment | no meaningful change | q1_table_ablation | weakest prior; acts as a regulariser |
| random type-preserving graph | lower PathF1; detection may be similar | q1_table_main, q1_table_hard | features are identical, only the topology is wrong |
| FlatTCN+Edge (same inputs, matched params) | no confident prior on detection F1 | q1_table_main, q1_table_hard | if it matches CLDT-Net, the gain comes from inputs, not structure; report as such |
