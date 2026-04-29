# Edge AIoT Baseline Experiment

本分支面向边缘计算应用，实验目标是为“软件需求驱动的面向 AIoT 的 chiplet 体系结构设计方法学”提供一个可跑通的轻量 baseline。

## 应用需求

- 低时延本地推理
- 中等规模传感器/视觉数据输入
- 边缘侧预处理、NPU 推理、轻量后处理协同
- 测试负载保持简单，重点验证 LEGOSim/InterChiplet 仿真与报告生成链路

## Baseline 架构

- 2 个 CPU/control chiplet
- 1 个 sensor-DSP/preprocess chiplet
- 1 个 NPU inference chiplet
- 1 个 lightweight GPU/postprocess chiplet
- 6x6 mesh 坐标空间下短跳通信放置

## 运行命令

```bash
cd /Users/herbet/code/Chiplet_DSE/LEGOSIM_MICRO
experiments/run_baseline.sh experiments/baselines/edge_aiot
```

服务器上运行：

```bash
cd /home/hujian/LEGOSIM_MICRO
experiments/run_baseline.sh experiments/baselines/edge_aiot
```

## 当前结果

- Final cycle: 356
- Inter-chiplet transactions: 3
- Estimated traffic: 59 flits
- Report: `experiments/baselines/edge_aiot/reports/report.md`
