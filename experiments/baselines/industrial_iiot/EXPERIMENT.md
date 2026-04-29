# Industrial IIoT Baseline Experiment

本分支面向工业物联网应用，实验目标是为“软件需求驱动的面向 AIoT 的 chiplet 体系结构设计方法学”提供一个偏确定性通信和可靠控制的可跑通 baseline。

## 应用需求

- 工业网关数据聚合
- 控制环路通信具备更强确定性
- 异常检测 NPU 与日志/存储 chiplet 协同
- 通信参数相对保守，用于体现可靠性、隔离和控制类负载开销

## Baseline 架构

- 冗余 CPU/control chiplet
- IO gateway/aggregation chiplet
- NPU anomaly-detection chiplet
- memory/logging chiplet
- 6x6 mesh 坐标空间下保留更高通信延迟模型

## 运行命令

```bash
cd /Users/herbet/code/Chiplet_DSE/LEGOSIM_MICRO
experiments/run_baseline.sh experiments/baselines/industrial_iiot
```

服务器上运行：

```bash
cd /home/hujian/LEGOSIM_MICRO
experiments/run_baseline.sh experiments/baselines/industrial_iiot
```

## 当前结果

- Final cycle: 556
- Inter-chiplet transactions: 3
- Estimated traffic: 91 flits
- Report: `experiments/baselines/industrial_iiot/reports/report.md`
