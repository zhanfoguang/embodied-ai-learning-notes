# Task02 打卡草稿

## easy 模式

这次 Task02 我主要理解了视觉感知、仿真环境和训练范式之间的关系。视觉感知不是单纯“看图”，而是要帮助机器人获得目标位置、距离、分割区域和可操作信息；仿真环境提供了一个可重复试错的虚拟世界，可以降低真实机器人训练成本；训练范式则让 agent 通过数据、示范或奖励逐步形成策略。我也跑了一个轻量 toy demo，用深度图、目标 mask 和抓取注意力热图来理解视觉信息如何变成可行动的信息。

## normal 模式标题

```text
Task02：我先把视觉感知、仿真和训练范式接到一起
```

## GitHub 上传建议

建议新建公开仓库：

```text
embodied-ai-task02-notes
```

仓库结构：

```text
README.md
demos/task02_perception_toy_demo.py
outputs/depth_map.csv
outputs/grasp_attention.svg
```

