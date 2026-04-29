# industrial_iiot Baseline Report

- Baseline architecture: redundant CPU/control chiplets, IO aggregation chiplet, NPU anomaly-detection chiplet, and memory chiplet on a 6x6 mesh
- Requirement focus: deterministic gateway aggregation, control-loop traffic, and reliability-oriented communication
- Final converged cycle: 556
- Inter-chiplet transactions: 3
- Estimated traffic: 91 flits
- Delay records: 3

## Notes

This baseline models heavier, more deterministic gateway-to-control and logging traffic. Latency parameters are intentionally more conservative than the edge baseline to reflect reliability and isolation overhead.
