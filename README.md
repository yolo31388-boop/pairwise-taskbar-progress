# pairwise-taskbar-progress

## 领域

应用开发

## 主题

任务栏进度与图标状态

## 说明

进度按汇总计算、失败按错误态、关闭按后台继续。

## 目录

- `desktop/__init__.py`
- `desktop/taskbar.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_taskbar.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
