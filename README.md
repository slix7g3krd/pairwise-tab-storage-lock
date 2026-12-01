# pairwise-tab-storage-lock

## 领域

应用开发

## 主题

跨标签存储锁与草稿合并

## 说明

写入按分区合并、锁按唯一令牌、草稿按版本向量。

## 目录

- `web/__init__.py`
- `web/storagelock.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_storagelock.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
