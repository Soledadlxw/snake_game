# 贪吃蛇

基于 Pygame 的经典贪吃蛇游戏。

## 运行方式

```bash
cd snake
python3 snake.py
```

## 依赖

- Python 3.10+
- Pygame 2.x

安装依赖：

```bash
pip3 install -r requirements.txt
```

## 操作

| 按键 | 功能 |
|------|------|
| ↑ ↓ ← → 或 W A S D | 控制蛇的方向 |
| P | 暂停 / 继续 |
| R | 游戏结束后重新开始 |
| Esc | 退出游戏 |

## 功能特性

- 经典贪吃蛇玩法：吃食物变长、撞墙或撞到自己则游戏结束
- 得分与最高分记录（保存在 `snake/highscore.json`）
- 暂停与重新开始
- 可通过 `snake/config.json` 调整窗口大小、网格、帧率与配色
