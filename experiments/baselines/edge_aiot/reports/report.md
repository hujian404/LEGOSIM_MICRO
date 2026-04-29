# edge_aiot Baseline Report

- Baseline architecture: 2 CPU control chiplets, 1 NPU inference chiplet, 1 lightweight GPU/DSP chiplet on a 6x6 mesh
- Requirement focus: low-latency local inference with moderate sensor bandwidth
- Final converged cycle: 356
- Inter-chiplet transactions: 3
- Estimated traffic: 59 flits
- Delay records: 3

## Notes

This baseline favors short-hop placement for camera/sensor preprocessing, NPU inference, and post-processing. The synthetic load keeps traffic small so the complete InterChiplet report path runs quickly.
