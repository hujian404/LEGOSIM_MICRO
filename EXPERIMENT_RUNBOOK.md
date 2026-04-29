# LEGOSim AIoT Baseline Runbook

本工程基于 `FCAS-LAB/LEGOSIM_MICRO`，本地保留 `upstream` 指向原仓库，`origin` 指向个人仓库。请不要向原工程提交 PR；本工程仅用于学习和实验。

## 1. 本地运行

进入工程目录：

```bash
cd /Users/herbet/code/Chiplet_DSE/LEGOSIM_MICRO
```

构建核心 InterChiplet 仿真器：

```bash
cmake -S interchiplet -B interchiplet/build \
  -DLEGOSIM_ENABLE_CUDA=OFF \
  -DBoost_NO_BOOST_CMAKE=ON

cmake --build interchiplet/build -j4
```

运行边缘计算 AIoT baseline：

```bash
experiments/run_baseline.sh experiments/baselines/edge_aiot
```

运行工业物联网 IIoT baseline：

```bash
experiments/run_baseline.sh experiments/baselines/industrial_iiot
```

查看 reports：

```bash
cat experiments/baselines/edge_aiot/reports/report.md
cat experiments/baselines/edge_aiot/reports/summary.json

cat experiments/baselines/industrial_iiot/reports/report.md
cat experiments/baselines/industrial_iiot/reports/summary.json
```

当前已跑通的基准结果：

| Baseline | Final cycle | Transactions | Traffic |
| --- | ---: | ---: | ---: |
| edge_aiot | 356 | 3 | 59 flits |
| industrial_iiot | 556 | 3 | 91 flits |

## 2. 服务器运行

登录服务器：

```bash
ssh hujian@10.156.154.31
```

进入服务器工程目录：

```bash
cd /home/hujian/LEGOSIM_MICRO
```

构建核心 InterChiplet 仿真器：

```bash
cmake -S interchiplet -B interchiplet/build \
  -DLEGOSIM_ENABLE_CUDA=OFF \
  -DBoost_NO_BOOST_CMAKE=ON

cmake --build interchiplet/build -j4
```

运行两组 baseline：

```bash
experiments/run_baseline.sh experiments/baselines/edge_aiot
experiments/run_baseline.sh experiments/baselines/industrial_iiot
```

查看服务器 reports：

```bash
cat experiments/baselines/edge_aiot/reports/report.md
cat experiments/baselines/industrial_iiot/reports/report.md
```

## 3. 本地与服务器同步

从本地同步到服务器：

```bash
rsync -az --delete \
  --exclude interchiplet/build/ \
  --exclude interchiplet/bin/ \
  --exclude interchiplet/lib/ \
  /Users/herbet/code/Chiplet_DSE/LEGOSIM_MICRO/ \
  hujian@10.156.154.31:/home/hujian/LEGOSIM_MICRO/
```

从服务器同步 reports 回本地：

```bash
rsync -az \
  hujian@10.156.154.31:/home/hujian/LEGOSIM_MICRO/experiments/baselines/ \
  /Users/herbet/code/Chiplet_DSE/LEGOSIM_MICRO/experiments/baselines/
```

## 4. GitHub 手动同步

### 4.1 创建个人仓库或 fork

推荐方式：

1. 打开 `https://github.com/FCAS-LAB/LEGOSIM_MICRO`
2. 点击 `Fork`
3. Owner 选择 `hujian404`
4. Repository name 建议使用 `LEGOSIM_MICRO`
5. 不要向原仓库提交 PR

也可以在 `https://github.com/new` 手动创建空仓库：

```text
Owner: hujian404
Repository name: LEGOSIM_MICRO
Visibility: Public 或 Private 均可
```

### 4.2 检查 remote

本地检查：

```bash
cd /Users/herbet/code/Chiplet_DSE/LEGOSIM_MICRO
git remote -v
```

期望看到：

```text
origin    https://github.com/hujian404/LEGOSIM_MICRO.git
upstream  https://github.com/FCAS-LAB/LEGOSIM_MICRO.git
```

如果 `origin` 不对，重新设置：

```bash
git remote set-url origin https://github.com/hujian404/LEGOSIM_MICRO.git
```

如果缺少 `upstream`，添加：

```bash
git remote add upstream https://github.com/FCAS-LAB/LEGOSIM_MICRO.git
```

### 4.3 推送到个人 GitHub

推送 main 和两个实验分支：

```bash
git push -u origin main
git push -u origin edge-aiot-baseline
git push -u origin industrial-iiot-baseline
```

或者一次性推送：

```bash
git push -u origin main edge-aiot-baseline industrial-iiot-baseline
```

### 4.4 后续更新个人仓库

本地有新提交后：

```bash
git status
git add <changed-files>
git commit -m "Describe your experiment change"
git push
```

### 4.5 从原工程同步更新

如果以后想拉取原项目更新：

```bash
git fetch upstream
git checkout main
git merge upstream/main
```

如有冲突，解决后：

```bash
git add <resolved-files>
git commit
git push origin main
```

## 5. 常用检查命令

查看当前分支和改动：

```bash
git status --short --branch
```

查看本地分支：

```bash
git branch --list
```

查看最近提交：

```bash
git log --oneline --decorate --max-count=5 --all
```

查看构建产物是否存在：

```bash
test -x interchiplet/bin/interchiplet && echo "interchiplet ok"
```

查看报告摘要：

```bash
cat experiments/baselines/*/reports/summary.json
```
