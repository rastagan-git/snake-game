# Snake Game

简单的贪吃蛇小游戏，Python + tkinter（标准库，无外部依赖）。

## 玩法

- 方向键（↑ ↓ ← →）控制方向
- 吃到红色食物得分，撞墙或撞到自己游戏结束
- 游戏结束后按 **空格** 重新开始

## 下载 .exe（Windows）

每次推送代码后，GitHub Actions 会自动在 Windows 上构建 `snake.exe`。

- **正式版本**：[Releases](../../releases) 页面下载（推送 `v*` tag 时生成）
- **最新构建**：[Actions](../../actions) → 选择最新成功的 run → Artifacts → `snake-windows`

下载后双击 `snake.exe` 直接运行即可。

## 本地运行（任意平台）

```bash
python snake.py
```

需要 Python 3.x（自带 tkinter）。
