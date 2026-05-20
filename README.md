# FastAPI Enterprise Skeleton

企业级 FastAPI + Jinja2 项目骨架，包含分层架构、ORM、认证、模板渲染、统一异常、日志、测试等基础设施。

## 目录结构

```
.
├── app/
│   ├── api/                # 路由层（按版本划分）
│   │   ├── deps.py         # 依赖注入
│   │   └── v1/
│   │       ├── router.py
│   │       └── endpoints/  # 各资源端点
│   ├── core/               # 核心：配置、安全、日志
│   ├── db/                 # 数据库会话与基类
│   ├── models/             # SQLAlchemy ORM 模型
│   ├── schemas/            # Pydantic 模型
│   ├── services/           # 业务逻辑层
│   ├── repositories/       # 数据访问层
│   ├── templates/          # Jinja2 模板
│   ├── static/             # 静态资源
│   ├── web/                # 页面路由（Jinja2 渲染）
│   ├── middlewares.py      # 中间件
│   ├── exceptions.py       # 异常与处理器
│   └── main.py             # 应用入口
├── alembic/                # 数据库迁移
├── tests/                  # pytest 测试
├── .env.example
├── pyproject.toml
└── requirements.txt
```

## 快速开始

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
uvicorn app.main:app --reload
```

访问：
- 首页：http://127.0.0.1:8000/
- API 文档：http://127.0.0.1:8000/docs
- 健康检查：http://127.0.0.1:8000/api/v1/health

## 数据库迁移

```powershell
alembic revision --autogenerate -m "init"
alembic upgrade head
```

## 测试

```powershell
pytest -q
```
