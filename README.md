# FastAPI 权限系统

这是一个用于学习 FastAPI 的基础后端项目。

## 环境要求

- Python 3.12
- MySQL（本地开发可用 localhost:3306）

## 本地启动

在项目根目录执行：

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

按本机 MySQL 账号修改 `.env` 中的 `DB_USER` 和 `DB_PASSWORD`，并确保已创建 `fastapi` 数据库。然后启动：

```powershell
python -m uvicorn app.main:app --reload --port 8080
```

打开 `http://127.0.0.1:8080/` 查看根路由，API 文档位于 `http://127.0.0.1:8080/docs`。

## 配置

本地配置放在 `.env`。真实 `.env` 不提交到 Git；可参考 `.env.example` 创建本地配置文件。
