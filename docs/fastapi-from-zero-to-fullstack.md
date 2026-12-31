# FastAPI 从 0 到全栈实战

> 写给前端开发者的 TaskFlow 学习手册：从第一个接口，到可测试、可部署、可对接前端的 REST API。

你熟悉页面、组件、请求和 TypeScript，这已经是很好的起点。接下来缺的不是“再学一门语法”，而是把请求从浏览器送进数据库、再安全地送回浏览器的完整链路走通。本教程就以你当前的 `fastapiProject` 起步工程为基础，一步一步完成一个团队任务看板后端 **TaskFlow**。

**读完并做完后，你会得到：**

- 一个可运行的 FastAPI 项目：注册、登录、JWT 鉴权、项目成员权限、任务 CRUD、筛选、搜索、分页。
- 一套自动化测试，覆盖登录失效、越权、成员移除、任务更新等关键规则。
- 一份可以直接生成 TypeScript 类型的 OpenAPI 契约，以及一份可复用的前端请求封装。
- 一张部署检查清单：数据库切换、CORS、生产配置、Docker 和下一步进阶路线。

***

## 开始之前：这份教程怎么用

### 适合谁

- 会 JavaScript / TypeScript，能看懂 `fetch`、Promise、对象和数组。
- Python 基础薄弱或为零，没有关系；第 2 章只讲本项目用得到的部分。
- 用过或愿意使用命令行，目前是 Windows 环境。其他系统的命令基本一致，只需替换路径和虚拟环境激活方式。

### 学习节奏

建议 **6 周、每周 5～7 小时**，总计约 30～40 小时。每章按“读 20 分钟 → 亲手输入代码 → 跑验收 → 用自己的话复述”的节奏进行。不要只复制粘贴，手敲能让你更早发现缩进、拼写和导入问题。

| 周次      | 章节       | 重点                          | 完成标志                  |
| ------- | -------- | --------------------------- | --------------------- |
| 第 1 周   | 第 0～2 章  | 学习地图、环境启动、Python 最小知识       | 能启动项目并在 `/docs` 调通接口  |
| 第 2 周   | 第 3～4 章  | Pydantic 契约、路由、依赖注入、数据库与迁移  | 用 SQLite 建好 5 张业务表    |
| 第 3 周   | 第 5 章    | 密码哈希、JWT、注册登录、当前用户          | 能注册、登录并访问 `/users/me` |
| 第 3～4 周 | 第 6 章    | 项目、成员、任务、权限、筛选分页            | 两个用户能完成一套协作流程         |
| 第 5 周   | 第 7～8 章  | pytest、错误处理、OpenAPI 类型、前端接入 | 测试全绿，前端能创建并拖动任务       |
| 第 6 周   | 第 9～10 章 | 异步取舍、MySQL、部署、面试自测          | 完成验收清单，能讲清设计决策        |

### 针对当前工程做出的四个决定

目录里已经有一套起步代码，本教程不会另起炉灶，也不会让你在多个教程的技术栈之间来回切换：

1. **沿用现有结构**：`app/routes.py` 是入口，`controller`、`config`、`database` 目录继续使用。
2. **数据库先用 SQLite，部署再切 MySQL**：当前 `app/config/database.py` 支持用 `DATABASE_URL` 覆盖 `DB_*` 设置。学习阶段写入 `DATABASE_URL=sqlite:///./dev.db`，零安装即可练习；上线前切回 MySQL 并做迁移验证。
3. **使用 SQLAlchemy 2.x + 原生 Pydantic，不引入 SQLModel**：可选的 ORM 映射写法很多，但你已经安装了 SQLAlchemy，而且“Pydantic 管接口契约、SQLAlchemy 管数据库映射”的分离更利于理解职责。
4. **迁移继续使用现有的 `python -m app.database.migrator`**：它底层使用 Alembic，但有自己的迁移目录和记录表。**不要再执行 `alembic init` 建第二套迁移体系**，否则同一个数据库会有两个升级入口。

> **版本说明**：教程按当前工程实际安装的版本验证：Python 3.14.6、FastAPI 0.168.4、Pydantic 2.14.4、SQLAlchemy 2.1.10、PyJWT 2.15.1、pwdlib 0.4.2（2026-12-22 实测）。项目声明 `requires-python >= 3.12`，正文没有使用 3.14 专属语法。FastAPI 迭代较快，如果新版本文档与你看到的有细微差异，以报错信息和官方文档为准。

### 三条约定

- 所有命令默认在项目根目录 `D:\C\code\fastapiProject` 执行。路径不对时，Python 常常报 `ModuleNotFoundError: No module named 'app'`。
- 每次只推进一章；一章验收通过后提交一次 Git。目录当前还不是 Git 仓库，建议先建立基线：

```powershell
git init
git add .
git commit -m "chore: 保存 FastAPI 起步工程"
```

- `.env`、SQLite 数据库文件和测试数据目录不要提交。第 4、7 章会把它们加入 `.gitignore`。

***

## 目录

- [第 0 章 全栈地图：前端开发者眼里的 FastAPI](#ch0)
- [第 1 章 跑起来：第一个请求如何穿过 FastAPI](#ch1)
- [第 2 章 Python 最小必要知识](#ch2)
- [第 3 章 Pydantic、路由与依赖注入](#ch3)
- [第 4 章 数据库：从内存字典到持久化数据](#ch4)
- [第 5 章 认证：注册、登录与 JWT](#ch5)
- [第 6 章 实战：项目、成员与任务 API](#ch6)
- [第 7 章 测试：用自动化守住规则](#ch7)
- [第 8 章 对接前端：CORS、类型生成与请求封装](#ch8)
- [第 9 章 进阶与部署：离上线还差哪些步骤](#ch9)
- [第 10 章 毕业验收与下一步](#ch10)
- [附录 A 命令速查](#appendix-a)
- [附录 B 常见报错排查](#appendix-b)
- [附录 C 官方学习资源](#appendix-c)

***

<a id="ch0"></a>

## 第 0 章 全栈地图：前端开发者眼里的 FastAPI

**本章目标**：知道一次登录请求经过哪些层，以及每一层由谁负责。预计 20 分钟。

### 一次请求的旅程

```text
React/Vue 组件
  → fetch("POST /auth/login", { email, password })
  → Nginx / Vite 代理（可选）
  → Uvicorn（ASGI 服务器，负责监听端口、收发 HTTP 报文）
  → FastAPI（路由匹配、参数解析、依赖注入、生成 OpenAPI）
  → Pydantic（校验并转换请求 JSON）
  → Controller（处理 HTTP 语义：状态码、响应模型）
  → Service（业务规则：是不是项目成员？能不能删除？）
  → SQLAlchemy Session（对象到 SQL 的映射、事务）
  → SQLite / MySQL
  → 原路返回 JSON：成功数据，或统一格式的错误 { "detail": "..." }
```

把这张图和前端对照起来：

| 前端熟悉的东西                | 后端对应物                             | 本项目用到的                     |
| ---------------------- | --------------------------------- | -------------------------- |
| React Router 的页面路由     | 路径路由 + HTTP 方法                    | `@router.get("/projects")` |
| TypeScript 接口 / Zod 校验 | Pydantic 请求与响应模型                  | `ProjectCreate`、`TaskRead` |
| Promise / `fetch`      | 一次 HTTP 请求与响应                     | `fetch`、`TestClient`       |
| 全局状态管理                 | 数据库是跨请求、跨用户的持久状态                  | SQLite / MySQL             |
| 表单提交与校验错误              | 422 校验失败、400 业务规则失败、409 冲突        | `HTTPException`            |
| 环境变量 `import.meta.env` | Python 进程的环境变量与 `.env`            | `os.getenv`                |
| npm / pnpm / lockfile  | uv / `pyproject.toml` / `uv.lock` | `uv add`、`uv sync`         |

### FastAPI 到底替你做了什么

- **路由与参数绑定**：函数参数名和类型注解会变成路径参数、查询参数或 JSON 请求体，不需要手写解析。
- **运行时校验**：类型不对、缺少必填字段、字符串太短，会在进入业务函数之前返回 422。
- **自动文档**：根据路由和 Pydantic 模型生成 `/docs` 和 `/openapi.json`。前端可以据此生成 TypeScript 类型。
- **依赖注入**：数据库会话、当前登录用户等通过 `Depends` 注入，方便复用，也方便测试时替换。
- **同步 / 异步兼容**：普通 `def` 接口会在线程池中执行；用了异步数据库或 HTTP 客户端时，可以写 `async def` 配合 `await`。

### 最终项目 TaskFlow

一个用于小团队协作的任务看板后端，前端可以用任何框架实现。

| 模块    | 能力                                        |
| ----- | ----------------------------------------- |
| 用户与认证 | 邮箱注册、Argon2 密码哈希、登录签发 JWT、查看当前用户          |
| 项目    | 创建、列表、详情、修改、删除；创建者自动成为所有者                 |
| 成员    | 所有者按邮箱邀请已注册用户、查看成员、移除成员                   |
| 任务    | 新建、详情、修改状态/优先级/负责人/截止日、删除                 |
| 查询    | 按状态、优先级筛选，按标题或描述搜索，分页                     |
| 权限    | 仅成员可见项目；只有所有者能删项目和管理成员；负责人必须是项目成员         |
| 工程化   | 数据库迁移、自动化测试、CORS、OpenAPI 类型生成、Docker 参考配置 |

**本教程不实现**：评论、附件上传、消息通知、找回密码、刷新令牌、第三方登录、实时推送。先把一条完整链路走通，再扩展比一开始铺十个半成品更有价值。

<a id="ch1"></a>

## 第 1 章 跑起来：第一个请求如何穿过 FastAPI

**本章目标**：启动现有工程，看懂第一个请求的生命周期，并亲手增加一个带查询参数校验的接口。预计 1～2 小时。

### 1.1 启动现有工程

先确认你在项目根目录，然后同步依赖并启动：

```powershell
uv sync
uv run uvicorn app.routes:app --reload --env-file .env
```

如果你之前打开过 `.venv` 或使用 IDE，可能需要重新加载解释器。也可以直接激活虚拟环境，但本教程统一用 `uv run`，少一步激活：

```powershell
.\.venv\Scripts\Activate.ps1
```

> 如果 PowerShell 拦截激活脚本，不必修改执行策略，直接用 `uv run ...` 即可。

看到类似输出就成功了：

```text
Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

打开三个地址：

- <http://127.0.0.1:8000/>：返回 `{"message":"Hello from fastapi-foundry"}`。
- <http://127.0.0.1:8000/docs>：Swagger UI，可以点 **Try it out** 直接发请求。
- <http://127.0.0.1:8000/openapi.json>：机器可读的接口契约。

依次试试 `/docs` 里的 `GET /` 和 `GET /hello/{name}`。后者把 `name` 填成 `Ada`，会得到 `{"message":"Hello Ada"}`。**能用文档页调通，是后面每一章最低限度的验收方式。**

这条启动命令的每一段都有含义：

| 片段                | 作用                                        |
| ----------------- | ----------------------------------------- |
| `uv run`          | 使用项目的虚拟环境运行，不必手动激活                        |
| `uvicorn`         | ASGI 服务器，负责真正监听 TCP 端口                    |
| `app.routes:app`  | 从 `app/routes.py` 导入名为 `app` 的 FastAPI 实例 |
| `--reload`        | 文件保存后自动重启，仅开发时使用                          |
| `--env-file .env` | 启动前读取 `.env` 到进程环境变量；现有配置用 `os.getenv` 读取 |

> **重要**：`--env-file .env` 不是装饰。不加时，`app/config/database.py` 读不到你在 `.env` 里写的数据库配置，只会退回到代码里的默认值。

### 1.2 添加健康检查与带校验的问候接口

打开 `app/routes.py`，在文件顶部的导入区补上 `Annotated`、`Literal` 和 `Query`，再添加 `/health`，并把 `/hello/{name}` 改成支持 `?lang=zh|en`：

```python
"""Application routes."""

from typing import Annotated, Literal

from fastapi import FastAPI, Query

from app.config.app import APP_NAME, DEBUG
from app.controller.home_controller import HomeController

app = FastAPI(title=APP_NAME, debug=DEBUG)

home_controller = HomeController()


@app.get("/", tags=["示例"])
def root() -> dict[str, str]:
    return home_controller.index()


@app.get("/health", tags=["系统"])
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/hello/{name}", tags=["示例"])
def say_hello_world(
    name: str,
    lang: Annotated[Literal["zh", "en"], Query()] = "en",
) -> dict[str, str]:
    if lang == "zh":
        return {"message": f"你好，{name}"}
    return {"message": f"Hello {name}"}
```

保存后 Uvicorn 会自动重载。刷新 `/docs`，现在应该能看到按标签分组的四个接口。用浏览器或 PowerShell 验证：

```powershell
Invoke-RestMethod http://127.0.0.1:8000/health
Invoke-RestMethod http://127.0.0.1:8000/hello/Ada?lang=zh
```

再试试故意传错值：

```powershell
Invoke-WebRequest http://127.0.0.1:8000/hello/Ada?lang=fr
```

会得到 **422 Unprocessable Entity**。响应里的 `detail[0]` 大致长这样：

```json
{
  "loc": ["query", "lang"],
  "msg": "Input should be 'zh' or 'en'",
  "type": "literal_error"
}
```

你没有写任何 `if lang not in ...` 的校验代码，FastAPI 根据 `Literal["zh", "en"]` 自动拦截了。这就是“类型即契约”。

### 1.3 路径参数、查询参数和函数参数

| 参数写在                        | 例子                             | 在函数里的来源                            |
| --------------------------- | ------------------------------ | ---------------------------------- |
| 路径里带花括号                     | `/hello/{name}`                | `name: str` 接收路径片段                 |
| 函数参数有默认值、且不在路径里             | `?lang=zh&page=2`              | `lang: ... = "en"`、`page: int = 1` |
| Pydantic 模型类型的参数            | `POST /auth/register` 的 JSON 体 | `payload: UserRegister`            |
| `Depends(...)` 标注的参数        | 数据库会话、当前用户                     | 由依赖函数提供                            |
| `Header(...)`、`Cookie(...)` | 自定义请求头、Cookie                  | 从请求头或 Cookie 读取                    |

`Annotated[Literal["zh", "en"], Query()]` 可以读作：“这是查询参数，它的值只能是 `zh` 或 `en`”。`Annotated` 把“业务类型”和“FastAPI 的额外元信息”写在一起，是现代 FastAPI 推荐的写法。

### 1.4 HTTP 语义：和写接口时的约定

| 方法     | 典型用途        | 幂等？   | 本项目例子                               |
| ------ | ----------- | ----- | ----------------------------------- |
| GET    | 读取资源，不应修改数据 | 是     | `GET /projects`                     |
| POST   | 创建资源或触发动作   | 否     | `POST /projects`、`POST /auth/login` |
| PATCH  | 只更新请求里出现的字段 | 通常不保证 | `PATCH /tasks/{task_id}`            |
| PUT    | 整体替换        | 是     | 本项目不使用                              |
| DELETE | 删除资源        | 是     | `DELETE /tasks/{task_id}`           |

**幂等**的意思是：同一个请求重复发送多次，对服务器状态的影响与发送一次相同。

状态码记住这几类就够开始了：

- `200 OK`：查询或修改成功；`201 Created`：创建成功；`204 No Content`：删除成功且没有响应体。
- `400 Bad Request`：请求格式没大问题，但违反业务规则；`401 Unauthorized`：未登录或凭证无效；`403 Forbidden`：已登录但权限不够；`404 Not Found`：资源不存在或对当前用户不可见。
- `409 Conflict`：与现有资源冲突，例如邮箱重复、重复添加成员。
- `422 Unprocessable Entity`：字段校验失败，FastAPI 默认使用。
- `500 Internal Server Error`：服务端没处理好的异常，不应把内部堆栈暴露给前端。

### 1.5 一次请求在 FastAPI 里经历什么

以 `GET /hello/Ada?lang=zh` 为例：

1. Uvicorn 把原始 HTTP 报文交给 FastAPI 的 ASGI 应用。
2. 路由匹配到 `say_hello_world`，从路径提取 `name="Ada"`、从查询串提取 `lang="zh"`。
3. FastAPI 校验类型和取值范围，然后按顺序注入参数并调用函数。
4. 函数返回字典，FastAPI 使用响应声明把 Python 对象序列化为 JSON，状态码默认 200。
5. 如果任何一步失败，异常被转换为对应 HTTP 响应，例如 422 或 500。

### 1.6 本章验收

- [ ] `/health` 返回 `{"status":"ok"}`，并在 `/docs` 中可见。
- [ ] `/hello/Ada?lang=zh` 返回中文问候，`lang=fr` 返回 422。
- [ ] 你能不看笔记说出 `app.routes:app` 中冒号前后分别是什么。
- [ ] 你能说出 401、403、404、409、422 各自的含义。

**加餐练习**：添加 `GET /about`，返回 `{"name": "TaskFlow", "version": "0.1.0"}`，并给它加上 `tags=["系统"]`。不需要写任何校验逻辑。

**常见卡点**：

- `Could not import module "app.routes"`：终端不在项目根目录，或文件名拼错。
- `[Errno 10048] address already in use`：8000 端口被占用，换 `--port 8001`，同时把访问地址改成 8001。
- 改了代码页面没变化：先确认保存，再看终端有没有自动重载或报错；`--reload` 只用于开发。
- 直接运行 `uvicorn app.routes:app`：可能用了另一个 Python 环境，统一用 `uv run uvicorn ...`。

<a id="ch2"></a>

## 第 2 章 Python 最小必要知识

**本章目标**：读懂后面所有 Python 代码，不被语法分散注意力。预计 1.5～2 小时。已经有 Python 基础的读者可以快速浏览，重点看“可变默认参数”和“同步 / 异步”两节。

### 2.1 从 TypeScript 迁移直觉

| 概念      | TypeScript / JavaScript         | Python                                 |
| ------- | ------------------------------- | -------------------------------------- |
| 定义变量    | `const count = 1`               | `count = 1`，不需要声明关键字                   |
| 空值      | `null` / `undefined`            | `None`                                 |
| 布尔值     | `true` / `false`                | `True` / `False`                       |
| 字符串模板   | `` `Hello ${name}` ``           | `f"Hello {name}"`                      |
| 对象 / 数组 | `{ id: 1 }` / `[1, 2]`          | `{"id": 1}` / `[1, 2]`；键通常用字符串         |
| 只读序列    | `as const`                      | `tuple`，如 `(1, "todo")`                |
| 类型联合    | `string \| null`                | `str \| None`；Python 3.10+ 写法          |
| 类型注解    | `function f(x: string): number` | `def f(x: str) -> int:`                |
| 函数返回    | `return value`                  | `return value`，没有返回值可省略                |
| 异常      | `throw new Error("x")`          | `raise ValueError("x")`                |
| 捕获异常    | `try { } catch (e) { }`         | `try: ... except ValueError as e: ...` |
| 代码块     | `{ }`                           | 冒号 + **缩进**（统一 4 个空格）                  |
| 布尔运算    | `&&` / `\|\|` / `!x`            | `and` / `or` / `not x`                 |
| 命名习惯    | `camelCase`                     | 变量、函数用 `snake_case`，类名用 `PascalCase`   |
| 模块      | `import x from "./x"`           | `from app.x import y`                  |

一个函数可能长这样：

```python
def format_task(
    title: str,
    priority: str = "medium",
    labels: list[str] | None = None,
) -> dict[str, object]:
    labels = labels or []
    return {"title": title.strip(), "priority": priority, "labels": labels}
```

几个要点：

- `title: str` 是类型提示，不是运行时强制检查；但 FastAPI 会读取它来做校验。
- `labels: list[str] | None = None` 表示“可以是字符串列表，也可以不传，不传时为 `None`”。
- **不要写 `labels: list[str] = []`**。Python 的默认参数在函数定义时只创建一次，多个调用会共享同一个列表，可能互相污染。用 `None` 作为占位，在函数内部再创建新列表。
- Pydantic 模型里对应写法是 `Field(default_factory=list)`，每创建一个模型实例都会调用一次工厂函数。

### 2.2 类、装饰器、with 和生成器

**类**用来组织数据和有关行为。本项目里有两类常见类：

```python
class TaskCreate(BaseModel):       # Pydantic 模型：描述请求体
    title: str

class Task(Base):                   # SQLAlchemy 模型：映射数据库表
    __tablename__ = "tasks"
```

暂时不用手写 `__init__`；Pydantic 和 SQLAlchemy 会接管实例创建。先会“读”和“用”即可。

**装饰器**是接收函数并返回新函数的高阶函数。FastAPI 的：

```python
@router.get("/tasks/{task_id}")
def get_task(task_id: int):
    ...
```

等价于“定义 `get_task` 后，把它和路径 `GET /tasks/{task_id}` 注册到路由表”。把它想成 Express 的 `router.get(path, handler)`，只是写成了声明式语法。

**`with` 上下文管理器**等价于带自动清理的 `try/finally`。后面的数据库会话会这样写：

```python
with SessionLocal() as session:
    ...
# 离开代码块时，无论是否发生异常，session 都会被关闭
```

FastAPI 的依赖函数 `get_db` 用了 `yield`：

```python
def get_db() -> Iterator[Session]:
    with SessionLocal() as session:
        yield session
```

`yield` 会把 session 交给接口函数；接口返回后，FastAPI 回到 `yield` 之后继续执行，关闭会话。所以**一个请求对应一个数据库会话，请求结束就归还连接**。

### 2.3 import 与项目结构

`from app.controller.project_controller import router` 的查找过程是：

1. 从当前工作目录（项目根）中找到 `app` 包 / 命名空间目录。
2. 找到 `app/controller/project_controller.py`。
3. 导入其中名为 `router` 的对象。

因此，“从项目根目录运行命令”非常重要。不要在两个不同目录里启动同一个项目，否则相对路径 `sqlite:///./dev.db` 也可能指到不同位置。

现有的 `app` 目录虽然没有每一层都放 `__init__.py`，仍能作为 Python 命名空间包工作。后面新增的 `model`、`schema`、`service`、`core` 目录会放 `__init__.py`，让包结构更明确，也方便把模型统一导入。两种方式不冲突。

### 2.4 同步与异步：先记住一条规则

JavaScript 的 `async/await` 你并不陌生。Python 也有同样的关键字，但 FastAPI 的运行方式有一点关键区别：

```python
@app.get("/sync")
def sync_endpoint():
    ...  # FastAPI 会把这个普通函数放到线程池里运行

@app.get("/async")
async def async_endpoint():
    ...  # 直接运行在事件循环中，函数内部不能做长时间阻塞操作
```

本项目使用**同步的 SQLAlchemy Session 和 PyMySQL 驱动**，所以接口函数统一写普通 `def`。FastAPI 会把它们放进线程池，不会阻塞事件循环。

下面这种组合要避免：

```python
@app.get("/bad")
async def bad(db: DBSession):
    db.scalars(select(Task))  # 同步数据库调用会阻塞事件循环
```

如果决定了使用 `async def`，就要把整条 I/O 链路换成异步版本：`AsyncSession`、异步数据库驱动、异步 HTTP 客户端，并记得给每个数据库调用加 `await`。只把 `def` 改成 `async def` 不会让数据库变快。第 9 章会给出迁移思路。

### 2.5 本章验收

- [ ] 能解释 `x: str | None = None` 的含义。
- [ ] 能说出为什么默认参数不直接写 `= []`。
- [ ] 能解释 `@router.get(...)` 做了什么。
- [ ] 能说出本项目使用 `def` 而不是 `async def` 的原因。

<a id="ch3"></a>

## 第 3 章 Pydantic、路由与依赖注入

**本章目标**：把内存中的笔记 API 写得有类型、有校验、有清晰路由；为真正的数据库版任务 API 做结构准备。预计 3～4 小时。

### 3.1 为什么不能直接收一个 dict

假设注册接口直接接收 JSON 字典，然后取出 `email`、`password`，那么任何字段拼写错误、类型错误、缺少字段，都可能变成运行到一半才出现的异常。Pydantic 把校验前置到接口边界：

- 必填字段缺失 → 422。
- 密码长度不足 → 422。
- `"assignee_id": "abc"` 不能转成整数 → 422。
- 多传了 `"role": "owner"` → 配合 `extra="forbid"` 直接 422，防止前端偷偷提权。
- 校验通过后，函数里拿到的是有类型、已转换好的对象，不再写一堆防御式判断。

对应关系：

| TypeScript / 前端                                | Pydantic                                |
| ---------------------------------------------- | --------------------------------------- |
| `interface Note { id: number; title: string }` | `class NoteRead(BaseModel): ...`        |
| Zod `z.object({...}).strict()`                 | `ConfigDict(extra="forbid")`            |
| Zod 的 `.min(1).max(80)`                        | `Field(min_length=1, max_length=80)`    |
| 表单错误 `issues[]`                                | 422 的 `detail[]`，每项含 `loc`、`msg`、`type` |

### 3.2 练习项目：一个有意只用内存的笔记 API

新建 `app/controller/practice_controller.py`。这个文件是**练习脚手架**，用内存字典模拟存储，服务重启数据就清空；它的存在是为了让你专注在 Pydantic 和路由语法上。最终项目完成后，可以从 `routes.py` 取消挂载或删除它。

```python
"""Chapter 3 practice: an in-memory notes API (not part of TaskFlow)."""

from datetime import datetime, timezone

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field, model_validator

router = APIRouter(prefix="/practice/notes", tags=["练习：用内存数据理解 CRUD"])


class NoteCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=80)
    content: str = Field(default="", max_length=2000)
    tags: list[str] = Field(default_factory=list, max_length=10)


class NotePatch(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str | None = Field(default=None, min_length=1, max_length=80)
    content: str | None = Field(default=None, max_length=2000)

    @model_validator(mode="after")
    def reject_null_title(self) -> "NotePatch":
        if "title" in self.model_fields_set and self.title is None:
            raise ValueError("title 不能为 null")
        return self


class NoteRead(BaseModel):
    id: int
    title: str
    content: str
    tags: list[str]
    created_at: datetime


notes: dict[int, NoteRead] = {}
next_id = 1


@router.post("", response_model=NoteRead, status_code=status.HTTP_201_CREATED)
def create_note(payload: NoteCreate) -> NoteRead:
    global next_id
    note = NoteRead(
        id=next_id,
        created_at=datetime.now(timezone.utc),
        **payload.model_dump(),
    )
    notes[note.id] = note
    next_id += 1
    return note


@router.get("", response_model=list[NoteRead])
def list_notes() -> list[NoteRead]:
    return list(notes.values())


@router.patch("/{note_id}", response_model=NoteRead)
def patch_note(note_id: int, payload: NotePatch) -> NoteRead:
    if note_id not in notes:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="笔记不存在")
    updated = notes[note_id].model_copy(update=payload.model_dump(exclude_unset=True))
    notes[note_id] = updated
    return updated
```

在 `app/routes.py` 中导入并挂载它：

```python
from app.controller.practice_controller import router as practice_router

app.include_router(practice_router)
```

刷新 `/docs`，在新分组里依次尝试：

1. `POST /practice/notes`，请求体 `{"title": "第一条笔记", "content": "hello", "tags": ["fastapi"]}` → 201，返回带 `id` 和 UTC 时间的对象。
2. 再发一次 `{"title": "   "}` → 422：去掉首尾空格后长度不足。
3. 发 `{"title": "x", "level": 1}` → 422：多出的 `level` 被 `extra="forbid"` 拒绝。
4. `GET /practice/notes` → 看到已创建的笔记。
5. `PATCH /practice/notes/1`，请求体 `{"title": "更新后的标题"}` → 只改标题，其他字段保持。
6. `PATCH /practice/notes/999` → 404；`PATCH /practice/notes/1` 传 `{"title": null}` → 422。

这里用到了几个 Pydantic v2 的常见 API：

| 写法                                      | 作用                                     |
| --------------------------------------- | -------------------------------------- |
| `BaseModel`                             | 所有请求 / 响应模型的基类                         |
| `ConfigDict(extra="forbid")`            | 禁止模型外字段；默认会忽略多余字段                      |
| `ConfigDict(str_strip_whitespace=True)` | 自动去掉字符串首尾空白，再做长度校验                     |
| `ConfigDict(from_attributes=True)`      | 允许从 ORM 对象属性读取数据，构造响应模型                |
| `Field(default_factory=list)`           | 每个实例拥有独立的默认列表                          |
| `payload.model_dump()`                  | 转为字典，用于写数据库或合并更新                       |
| `exclude_unset=True`                    | 只包含客户端明确提交的字段，实现 PATCH 的部分更新           |
| `@model_validator(mode="after")`        | 多字段或跨字段校验；这里让“省略 title”合法、“显式传 null”非法 |

> `model_copy(update=...)` 不会重新运行字段校验，所以这里能安全使用，是因为进入 `data` 的字段已经先通过了 `NotePatch` 的校验。如果更新值来自不受信任或未校验的来源，应重新构造模型或显式验证。

### 3.3 路由与应用组装

`APIRouter` 相当于一个“路由模块”或 Express Router：先在自己的文件里定义接口，最后在 `app/routes.py` 里 `include_router`。本项目后续会让每个领域一个 Controller：

```text
app/routes.py                        创建 FastAPI 实例，挂载所有 Router
app/controller/auth_controller.py    POST /auth/register、/auth/login
app/controller/user_controller.py    GET /users/me
app/controller/project_controller.py 项目的 CRUD 和成员接口
app/controller/task_controller.py    任务的 CRUD、筛选、分页
```

每个接口文件的骨架都是：

```python
router = APIRouter(prefix="/projects", tags=["项目"])

@router.post("", response_model=ProjectRead, status_code=201)
def create_project(...):
    ...
```

两点小坑：

- `prefix="/projects"` 加上路径 `""` 得到 `/projects`；写成 `"/"` 会得到 `/projects/`，前端请求不带尾斜杠时可能多一次 307 重定向。
- `response_model=ProjectRead` 既约束文档中的响应结构，也会过滤掉未声明的字段。注册接口因此不会把 `hashed_password` 泄露出去。

### 3.4 依赖注入：把公共准备工作声明出来

如果每个接口都手写“打开数据库会话、验证 token、查出当前用户、结束后关闭会话”，很快就会重复。FastAPI 的 `Depends` 可以把这些步骤声明为参数依赖：

```python
# 已存在于 app/config/sqlalchemy_connection.py
def get_db() -> Iterator[Session]:
    with SessionLocal() as session:
        yield session

# 第 5 章会写好这个类型别名
DBSession = Annotated[Session, Depends(get_db)]
CurrentUser = Annotated[User, Depends(get_current_user)]

@router.get("/users/me")
def read_me(current_user: CurrentUser):
    return current_user
```

调用链是：`read_me` 需要 `CurrentUser` → `get_current_user` 需要 token 和 `DBSession` → `DBSession` 需要 `get_db`。FastAPI 自动按依赖顺序执行、注入结果，并在响应结束后执行 `yield` 后的清理。**同一个请求中，同一个依赖默认只解析一次**，所以后续多个地方依赖 `DBSession` 时不会重复打开会话。

依赖注入还有两个好处：

- 业务函数只声明“我需要一个数据库会话 / 当前用户”，不关心它们如何制造，便于单测时替换。
- 以后加“必须登录”“必须管理员”等全局要求时，只需换一个依赖或在其上继续组合。

### 3.5 计划中的分层

到第 5、6 章会形成下面的结构。现在先认识职责，不要为了分层而分层：

```text
app/
├─ config/      环境配置、数据库连接、安全配置
├─ controller/  HTTP 层：解析参数、设置响应状态码、调用 service
├─ service/     业务规则与事务：权限判断、CRUD、筛选分页
├─ schema/      Pydantic 契约：请求体、响应体、枚举
├─ model/       SQLAlchemy ORM：表映射与关系
├─ core/        与 HTTP 无关的通用能力（密码、令牌）
├─ database/    迁移工具、迁移文件、数据库结构定义
├─ dependencies.py  可复用依赖（DBSession、CurrentUser）
└─ routes.py    app 入口 + include_router
```

一个请求进入后大致是 `controller → service → model/Session → 数据库`。Controller 不直接拼 SQL，Service 不关心 HTTP 路径；小项目里偶尔合并两层并非错误，但一旦出现“校验顺便查数据库、查数据库顺便判断权限”的混写，就该拆开。

### 3.6 本章验收

- [ ] 上面的笔记接口能创建、列出、修改，错误输入返回正确的 422 或 404。
- [ ] 解释 `response_model` 与函数返回类型注解各自的作用。
- [ ] 解释 `get_db` 中 `yield` 前后分别何时执行。
- [ ] 能说出 Controller、Service、Model、Schema 的职责。
- [ ] 能说出 `extra="forbid"` 为什么对注册接口很重要。

**加餐练习**：给 `NoteCreate` 增加 `done: bool = False`，并添加 `GET /practice/notes?done=true` 的过滤。提示：查询参数可用 `done: bool | None = None` 声明，FastAPI 会把 `"true"` 转成布尔值。

<a id="ch4"></a>

## 第 4 章 数据库：从内存字典到持久化数据

**本章目标**：让数据在服务重启后仍然存在；掌握 SQLAlchemy 模型、会话与迁移的配合。预计 5～7 小时。这是从“会写接口”跨到“会写后端”的关键一章。

### 4.1 先用 SQLite 把学习跑道铺平

SQLite 是一个单文件数据库，不需要安装服务端，非常适合学习 SQL 和 ORM。它不是“玩具”：很多桌面应用和中小型站点都在用；但高并发写入、网络访问和多实例部署时应使用 MySQL 或 PostgreSQL。

当前工程的 `app/config/database.py` 已经支持：只要设置了 `DATABASE_URL`，就优先使用它，否则用 `DB_*` 拼出 MySQL 连接串。打开 `.env`，在末尾追加一行：

```dotenv
DATABASE_URL=sqlite:///./dev.db
```

- `sqlite:///./dev.db` 表示项目根目录下的 `dev.db` 文件，**相对路径取决于启动命令时的工作目录**，所以始终从项目根启动。
- `.env` 不应提交，`dev.db` 也不应提交。起步仓库的 `.gitignore` 已包含下面的本地数据库规则；若你的副本没有，请补上：

```gitignore
# Local databases
*.db
*.db-*
```

- 可在 `.env.example` 末尾保留一行注释，提示以后的自己或队友：

```dotenv
# 学习阶段可取消注释；设置后覆盖上面的 DB_* 配置
# DATABASE_URL=sqlite:///./dev.db
```

注意不要取消 `.env.example` 里的注释，否则新同事复制时会误以为默认就是 SQLite。真实值只放在 `.env`。

### 4.2 先跑通现有迁移

在业务代码改动前，先确认迁移工具能工作：

```powershell
uv run --env-file .env python -m app.database.migrator migrate
uv run --env-file .env python -m app.database.migrator status
```

第一行把尚未应用的迁移按文件名顺序执行；第二行显示每个迁移是 `Pending` 还是 `Ran`。现在应该只有 `20261222102130_create_users_table`，它只创建带 `id`、`created_at`、`updated_at` 的 `users` 表。

检查 SQLite 中实际有哪些表：

```powershell
uv run --env-file .env python -c "from sqlalchemy import inspect; from app.config.sqlalchemy_connection import engine; print(inspect(engine).get_table_names())"
```

看到 `['foundry_migrations', 'users']`（顺序可能不同）就对了。`foundry_migrations` 是迁移工具自己的账本，记录哪些迁移已经执行。

再理解一下 `app/database/migrator.py` 的批次语义：

- 一次 `migrate` 命令里所有待执行迁移属于同一个 **batch**。
- `rollback` 撤销最近一个批次里的全部迁移，而不是只撤销最后一条。
- 失败会抛出 `MigrationError`；如果 MySQL 的 DDL 已经部分提交，需要手动检查数据库状态。不要在没备份的库上随意回滚。

### 4.3 数据模型设计

TaskFlow 用四张业务表描述关系：

```mermaid
erDiagram
    users ||--o{ projects : "owner_id 拥有"
    users ||--o{ project_members : "user_id 加入"
    projects ||--o{ project_members : "project_id 包含"
    projects ||--o{ tasks : "project_id 包含"
    users |o--o{ tasks : "assignee_id 负责"
    users ||--o{ tasks : "created_by_id 创建"
```

文字版：

- `users`：账号。邮箱唯一；保存 Argon2 哈希而不是明文密码；全局角色字段 `role` 先保留，当前注册都为 `member`。
- `projects`：项目。`owner_id` 指向创建者；项目被删除时，其成员关系和任务一并清理。
- `project_members`：用户与项目的多对多关联。`role` 是**项目内角色**（`owner` 或 `member`），和 `users.role` 不是同一个概念。`(project_id, user_id)` 必须有唯一约束，防止同一用户被重复添加。
- `tasks`：属于某个项目，可有负责人和截止日期。`assignee_id` 为可空外键：负责人被移除项目时由业务逻辑置空。`created_by_id` 记录创建者。

几个数据库基础：

| 概念             | 解释                    | 本项目例子                                         |
| -------------- | --------------------- | --------------------------------------------- |
| 主键 Primary Key | 唯一标识一行                | `users.id` 自增整数                               |
| 外键 Foreign Key | 一行的某列引用另一张表的主键        | `tasks.project_id → projects.id`              |
| 索引 Index       | 加速按某列查找，唯一索引还能约束重复值   | 唯一索引 `ix_users_email`；`tasks.project_id` 普通索引 |
| 事务 Transaction | 一组操作要么都成功，要么都撤销       | 删除项目时成员关系与任务一起删除                              |
| ORM            | 把类和对象映射到表和行           | `Task` 类 ↔ `tasks` 表                          |
| Session        | 一次数据库工作单元，跟踪对象变化、管理事务 | 每个请求一个 `Session`                              |

### 4.4 SQLAlchemy ORM 模型

新建 `app/model/` 目录，先写 `base.py`、`user.py`、`project.py`、`task.py` 和 `__init__.py`。这些文件只定义映射，**不负责建表**；建表交给迁移。

> 下面的 ORM 声明与 `app/database/` 里的迁移是两份独立描述。改了模型字段，必须再写一个迁移文件；不要只改模型，也不要让迁移文件 import 当前模型——迁移应永远记录“当时那一次变化”。

#### `app/model/base.py`

```python
"""Declarative base shared by all ORM models."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass
```

#### `app/model/user.py`

```python
"""User ORM model."""

from datetime import datetime

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from app.model.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    # 数据库里统一保存小写邮箱；唯一索引由迁移创建。
    email: Mapped[str] = mapped_column(String(255), nullable=False, unique=True, index=True)
    display_name: Mapped[str] = mapped_column(String(50), nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(16), nullable=False, server_default="member")
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.current_timestamp()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )
```

#### `app/model/project.py`

```python
"""Project and project-membership ORM models."""

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Index, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.model.base import Base


class Project(Base):
    __tablename__ = "projects"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    owner_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id"), nullable=False, index=True
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.current_timestamp()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )

    members: Mapped[list["ProjectMember"]] = relationship(
        back_populates="project", cascade="all, delete-orphan"
    )
    tasks: Mapped[list["Task"]] = relationship(
        back_populates="project", cascade="all, delete-orphan"
    )


class ProjectMember(Base):
    __tablename__ = "project_members"
    __table_args__ = (
        Index(
            "ix_project_members_project_id_user_id",
            "project_id",
            "user_id",
            unique=True,
        ),
        Index("ix_project_members_user_id", "user_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    project_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("projects.id", ondelete="CASCADE"), nullable=False
    )
    user_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    role: Mapped[str] = mapped_column(String(16), nullable=False, server_default="member")
    joined_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.current_timestamp()
    )

    project: Mapped["Project"] = relationship(back_populates="members")
    user: Mapped["User"] = relationship()
```

#### `app/model/task.py`

```python
"""Task ORM model."""

from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.model.base import Base


class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    project_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("projects.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    title: Mapped[str] = mapped_column(String(120), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(16), nullable=False, server_default="todo")
    priority: Mapped[str] = mapped_column(String(16), nullable=False, server_default="medium")
    assignee_id: Mapped[int | None] = mapped_column(
        Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True
    )
    created_by_id: Mapped[int] = mapped_column(
        Integer, ForeignKey("users.id"), nullable=False
    )
    due_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime, nullable=False, server_default=func.current_timestamp()
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        nullable=False,
        server_default=func.current_timestamp(),
        onupdate=func.current_timestamp(),
    )

    project: Mapped["Project"] = relationship(back_populates="tasks")
    assignee: Mapped["User | None"] = relationship(foreign_keys=[assignee_id])
    creator: Mapped["User"] = relationship(foreign_keys=[created_by_id])
```

#### `app/model/__init__.py`

```python
"""SQLAlchemy models."""

from app.model.base import Base
from app.model.project import Project, ProjectMember
from app.model.task import Task
from app.model.user import User

__all__ = ["Base", "Project", "ProjectMember", "Task", "User"]
```

几个读代码时要注意的点：

- `Mapped[int]` 与 `mapped_column(Integer, ...)`：前者提供类型信息，后者提供列约束。`Mapped[str | None]` 表示该列可空。
- `String(100)`、`String(255)` 是数据库列类型和长度；校验用的 `max_length=100` 仍然要在 Pydantic 里声明。
- `relationship` 是 ORM 层的便利功能：`project.members` 可以访问关联对象，`cascade="all, delete-orphan"` 让删除项目时 ORM 一并删除成员关系和任务。删除成员的接口还会额外把其负责的任务 `assignee_id` 置空。
- `foreign_keys=[...]`：`Task` 有两个指向 `users` 的外键，必须明确告诉 SQLAlchemy 每个关系用哪一列。
- `server_default` 是数据库侧默认值，`onupdate` 是 ORM 更新时使用的值；它们不会替代迁移中的定义。

### 4.5 给 SQLite 打开外键约束

SQLite 默认不执行外键约束。为了保证学习阶段的行为尽量接近 MySQL，需要在新建连接时执行 `PRAGMA foreign_keys=ON`。修改现有的 `app/config/sqlalchemy_connection.py`，在创建 `engine` 之后加入下面的 `event` 监听：

```python
from sqlalchemy import create_engine, event

# ... engine = create_engine(...) 保持现有代码不变 ...

# SQLite 默认不执行外键约束；打开连接时逐个启用。
if engine.dialect.name == "sqlite":

    @event.listens_for(engine, "connect")
    def _enable_sqlite_foreign_keys(dbapi_connection, _connection_record) -> None:
        cursor = dbapi_connection.cursor()
        cursor.execute("PRAGMA foreign_keys=ON")
        cursor.close()
```

MySQL 不需要这段，它默认执行外键约束。SQLite 和 MySQL 对删除、类型和锁的行为并不完全相同，所以第 9 章切换 MySQL 后仍要再跑一次迁移和关键用例。

### 4.6 编写迁移，而不是修改旧迁移

现在写两个新迁移文件。文件名必须以 14 位时间戳开头，`migrator.py` 用文件名排序决定执行顺序。这里用已有迁移之后的两个时间戳，放在 `app/database/`。

#### 迁移一：给 `users` 增加账号字段

新建 `app/database/20261222103000_add_user_profile_fields.py`：

```python
"""Add the profile and login fields the users table needs."""

from sqlalchemy import Column, String

from app.database.schema import Schema

TABLE = "users"


def upgrade(schema: Schema) -> None:
    schema.add_column(TABLE, Column("email", String(255), nullable=False))
    schema.add_column(TABLE, Column("display_name", String(50), nullable=False))
    schema.add_column(TABLE, Column("hashed_password", String(255), nullable=False))
    # 已有行会自动得到 'member'；以后新注册的用户由应用明确写入角色。
    schema.add_column(
        TABLE, Column("role", String(16), nullable=False, server_default="member")
    )
    schema.create_index(TABLE, ["email"], unique=True)


def downgrade(schema: Schema) -> None:
    schema.drop_index(TABLE, ["email"])
    schema.drop_column(TABLE, "role")
    schema.drop_column(TABLE, "hashed_password")
    schema.drop_column(TABLE, "display_name")
    schema.drop_column(TABLE, "email")
```

> 这里的 `users` 表在练习库中是空表，所以可以直接给新列加 `NOT NULL`。如果真实项目已有用户行，不能直接添加无默认值的非空列；要先加可空列、回填数据、校验无空值，再加非空约束，并给已有用户设计如何重新设置密码。

#### 迁移二：创建项目、成员关系和任务

新建 `app/database/20261222110000_create_projects_and_tasks.py`：

```python
"""Create projects, project memberships, and tasks."""

from sqlalchemy import Column, Date, DateTime, ForeignKey, Integer, String, Text, func

from app.database.schema import Schema, timestamps


def upgrade(schema: Schema) -> None:
    schema.create_table(
        "projects",
        Column("id", Integer, primary_key=True, autoincrement=True),
        Column("name", String(100), nullable=False),
        Column("description", Text, nullable=True),
        Column("owner_id", Integer, ForeignKey("users.id"), nullable=False),
        *timestamps(),
    )
    schema.create_index("projects", ["owner_id"])

    schema.create_table(
        "project_members",
        Column("id", Integer, primary_key=True, autoincrement=True),
        Column(
            "project_id",
            Integer,
            ForeignKey("projects.id", ondelete="CASCADE"),
            nullable=False,
        ),
        Column(
            "user_id",
            Integer,
            ForeignKey("users.id", ondelete="CASCADE"),
            nullable=False,
        ),
        Column("role", String(16), nullable=False, server_default="member"),
        Column(
            "joined_at",
            DateTime,
            nullable=False,
            server_default=func.current_timestamp(),
        ),
    )
    schema.create_index("project_members", ["project_id", "user_id"], unique=True)
    schema.create_index("project_members", ["user_id"])

    schema.create_table(
        "tasks",
        Column("id", Integer, primary_key=True, autoincrement=True),
        Column(
            "project_id",
            Integer,
            ForeignKey("projects.id", ondelete="CASCADE"),
            nullable=False,
        ),
        Column("title", String(120), nullable=False),
        Column("description", Text, nullable=True),
        Column("status", String(16), nullable=False, server_default="todo"),
        Column("priority", String(16), nullable=False, server_default="medium"),
        Column(
            "assignee_id",
            Integer,
            ForeignKey("users.id", ondelete="SET NULL"),
            nullable=True,
        ),
        Column("created_by_id", Integer, ForeignKey("users.id"), nullable=False),
        Column("due_date", Date, nullable=True),
        *timestamps(),
    )
    schema.create_index("tasks", ["project_id"])
    schema.create_index("tasks", ["assignee_id"])


def downgrade(schema: Schema) -> None:
    schema.drop_table("tasks")
    schema.drop_table("project_members")
    schema.drop_table("projects")
```

几个细节：

- `upgrade` 先建被引用的父表（`projects`、`users` 已存在），再建子表；`downgrade` 顺序相反，先删子表。
- `timestamps()` 是 `app/database/schema.py` 里已有的辅助函数，返回 `created_at` 和 `updated_at` 两列，和初始 `users` 表一致。
- `Schema` 是对 Alembic `Operations` 的薄封装。它提供 `create_table`、`add_column`、`create_index` 等方法；它**不导入你的 ORM 模型**，迁移文件因此是独立、可重放的历史记录。
- 唯一复合索引的名字由工具生成为 `ix_project_members_project_id_user_id`，和模型里 `Index(...)` 的名字一致；普通索引同理。

### 4.7 执行迁移并验证

```powershell
uv run --env-file .env python -m app.database.migrator migrate
uv run --env-file .env python -m app.database.migrator status
```

应该看到三个迁移都 `Ran`，且批次号合理。再检查表：

```powershell
uv run --env-file .env python -c "from sqlalchemy import inspect; from app.config.sqlalchemy_connection import engine; print(inspect(engine).get_table_names())"
```

应包含 `foundry_migrations`、`users`、`projects`、`project_members`、`tasks`。

如果想在开发库里验证回滚，**先确认里面没有要保留的数据**，然后：

```powershell
uv run --env-file .env python -m app.database.migrator rollback
uv run --env-file .env python -m app.database.migrator status
uv run --env-file .env python -m app.database.migrator migrate
```

如果你是在空的 `dev.db` 上第一次运行全部迁移，三条迁移属于同一批次，`rollback` 会把它们全部撤销（包括最初的 `users` 表），这是现有工具的批次语义。再次 `migrate` 会按顺序重建。若已有旧数据库，请先备份 `dev.db` 再练习。

### 4.8 本章验收

- [ ] `status` 显示 3 个迁移均已应用，表清单包含 4 张业务表和 1 张迁移记录表。
- [ ] 能解释 ORM 模型与迁移文件为什么必须分别维护。
- [ ] 能说出 `users.role` 和 `project_members.role` 的区别。
- [ ] 能说出 `project_members` 的唯一索引防止了什么问题。
- [ ] 能解释 `yield session` 与 `with SessionLocal() as session` 各自负责什么。

**加餐练习**：只凭记忆在纸上画出四张表的列和外键，然后对照模型检查。再思考：如果以后要支持“一个任务多个负责人”，应该新增什么表，而不是在 `tasks` 上直接加逗号分隔的字符串？

<a id="ch5"></a>

## 第 5 章 认证：注册、登录与 JWT

**本章目标**：安全地保存密码，实现注册和登录，让后续接口知道“现在是谁在请求”。预计 4～6 小时。

### 5.1 添加依赖与密钥配置

在项目根运行：

```powershell
uv add "pwdlib[argon2]" pyjwt python-multipart email-validator
```

| 依赖                 | 用途                                                  |
| ------------------ | --------------------------------------------------- |
| `pwdlib[argon2]`   | 使用 Argon2id 对密码做加盐哈希与校验                             |
| `pyjwt`            | 生成和验证 JWT（导入名仍是 `jwt`）                              |
| `python-multipart` | 解析 OAuth2 登录表单的 `application/x-www-form-urlencoded` |
| `email-validator`  | 让 Pydantic 的 `EmailStr` 可用                          |

生成一个足够长的随机密钥并把结果写进 `.env`：

```powershell
uv run python -c "import secrets; print(secrets.token_urlsafe(48))"
```

在 `.env` 里追加（值是上一步输出的真实内容）：

```dotenv
SECRET_KEY=<粘贴生成的随机字符串>
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

`.env.example` 里只写占位符，绝不写真实密钥：

```dotenv
SECRET_KEY=replace-with-a-long-random-string
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

**不要**把密钥提交到 Git、写进前端或硬编码到公开仓库。改了 `SECRET_KEY` 后，所有旧 token 立即失效，这是正常的。

### 5.2 安全配置与密码 / 令牌工具

#### `app/config/security.py`

```python
"""Security settings loaded from environment variables."""

import os

SECRET_KEY: str = os.getenv("SECRET_KEY", "")
if not SECRET_KEY:
    raise RuntimeError("缺少 SECRET_KEY：请在 .env 中设置一个足够长的随机字符串。")

ALGORITHM: str = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "30"))
```

注意：加上这段后，**如果启动命令没有带 `--env-file .env` 且进程环境中没有 `SECRET_KEY`，导入应用就会直接报错**。这是故意的，避免带着空密钥运行。后面所有启动命令都要带 `--env-file .env`。

#### `app/core/security.py`

新建 `app/core/__init__.py`（空文件即可），再写：

```python
"""Password hashing and signed access tokens."""

from datetime import datetime, timedelta, timezone

import jwt
from jwt.exceptions import InvalidTokenError
from pwdlib import PasswordHash

from app.config.security import ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM, SECRET_KEY

password_hash = PasswordHash.recommended()

# 用户不存在时也做一次同样耗时的校验，降低通过响应时间枚举邮箱的可能。
_DUMMY_HASH = password_hash.hash("not-a-real-user-password")


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hash.verify(plain_password, hashed_password)


def verify_dummy_password(password: str) -> None:
    password_hash.verify(password, _DUMMY_HASH)


def create_access_token(user_id: int, expires_delta: timedelta | None = None) -> str:
    expires_at = datetime.now(timezone.utc) + (
        expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    return jwt.encode(
        {"sub": str(user_id), "exp": expires_at},
        SECRET_KEY,
        algorithm=ALGORITHM,
    )


def decode_access_token(token: str) -> str | None:
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"require": ["exp", "sub"]},
        )
    except InvalidTokenError:
        return None
    subject = payload.get("sub")
    if isinstance(subject, str) and subject.isdigit():
        return subject
    return None
```

理解三件事：

1. **密码哈希不是加密**。Argon2 为每个密码加随机盐，同一个密码两次哈希结果不同；数据库只存哈希，永远不需要、也无法还原明文。校验时用 `verify` 对比。不要自己用 SHA-256 或 MD5“加密密码”。
2. **JWT 是签名令牌，不是加密令牌**。`sub`、`exp` 可以被任何拿到令牌的人看到，只是不能在不被察觉的情况下修改，因为签名会校验失败。令牌里只放用户 ID 和过期时间，不放密码、邮箱等敏感信息；本项目每次请求都按 `sub` 去数据库查用户。
3. **PyJWT 的 `jwt.decode` 要显式给出允许的算法列表**，并验证 `exp`、`sub` 存在；校验失败统一返回 `None`，由上层转换为 401，不把具体异常细节暴露给客户端。

### 5.3 请求和响应模型

新建 `app/schema/` 目录（以及空的 `__init__.py`）。先定义枚举，后面项目、任务和角色都会复用。

#### `app/schema/enums.py`

```python
"""Business enums shared by schemas and services."""

from enum import StrEnum


class Role(StrEnum):
    OWNER = "owner"
    MEMBER = "member"


class TaskStatus(StrEnum):
    TODO = "todo"
    DOING = "doing"
    DONE = "done"


class TaskPriority(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
```

`StrEnum` 继承自 `str`，所以序列化成 JSON 时就是 `"todo"`、`"owner"` 这样的字符串，而代码里可以写 `TaskStatus.TODO`，避免拼写错误。

#### `app/schema/auth.py`

```python
"""Schemas for registration, login, and the current user."""

from datetime import datetime
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, StringConstraints

from app.schema.enums import Role


class UserRegister(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: EmailStr
    display_name: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=50)
    ]
    password: str = Field(min_length=8, max_length=128)


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    email: EmailStr
    display_name: str
    role: Role
    created_at: datetime


class Token(BaseModel):
    access_token: str
    token_type: Literal["bearer"] = "bearer"
```

- `UserRegister.password` 故意**没有** `strip_whitespace`：空格可以是密码的一部分；长度上限 128 避免超长输入消耗哈希资源。
- `UserRead` 不包含 `hashed_password`，即使 ORM 对象有这个属性，响应模型也会过滤掉。
- `extra="forbid"` 让注册请求无法多传 `role` 或 `hashed_password` 之类的字段。
- `email-validator` 会规范化一部分邮箱格式；业务层仍统一转小写，避免大小写被当成不同账号。

### 5.4 从 Bearer 令牌解析当前用户

#### `app/dependencies.py`

```python
"""Reusable FastAPI dependencies."""

from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from app.config.sqlalchemy_connection import get_db
from app.core.security import decode_access_token
from app.model.user import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

DBSession = Annotated[Session, Depends(get_db)]


def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: DBSession,
) -> User:
    unauthorized = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="登录状态无效或已过期",
        headers={"WWW-Authenticate": "Bearer"},
    )
    user_id = decode_access_token(token)
    if user_id is None:
        raise unauthorized
    user = db.get(User, int(user_id))
    if user is None:
        raise unauthorized
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]
```

请求头应形如 `Authorization: Bearer eyJhbGci...`。`OAuth2PasswordBearer` 会自动从请求头提取 token；缺失时返回 401。`get_current_user` 再验证签名、过期时间和用户是否仍然存在。这样即使 token 里的用户 ID 被删了，也拿不到有效用户。

`DBSession` 和 `CurrentUser` 这两个别名只是简写；以后每个接口的参数 `db: DBSession, current_user: CurrentUser` 就自动带上会话和认证，不需要手动解析请求头。

### 5.5 注册与登录接口

#### `app/controller/auth_controller.py`

```python
"""Registration and login endpoints."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.core.security import (
    create_access_token,
    hash_password,
    verify_dummy_password,
    verify_password,
)
from app.dependencies import DBSession
from app.model.user import User
from app.schema.auth import Token, UserRead, UserRegister
from app.schema.enums import Role

router = APIRouter(prefix="/auth", tags=["认证"])


@router.post("/register", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def register(payload: UserRegister, db: DBSession) -> User:
    email = str(payload.email).strip().lower()
    if db.scalar(select(User.id).where(User.email == email)) is not None:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="该邮箱已注册")

    user = User(
        email=email,
        display_name=payload.display_name,
        hashed_password=hash_password(payload.password),
        role=Role.MEMBER.value,
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError:
        # 两个并发注册可能同时通过上面的查询，最终由唯一索引兜底。
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="该邮箱已注册"
        ) from None
    db.refresh(user)
    return user


@router.post("/login", response_model=Token)
def login(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: DBSession,
) -> Token:
    email = form.username.strip().lower()
    user = db.scalar(select(User).where(User.email == email))
    if user is None:
        verify_dummy_password(form.password)
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="邮箱或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not verify_password(form.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="邮箱或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return Token(access_token=create_access_token(user.id))
```

几个容易踩的点：

- **注册用 JSON，登录用表单**。这是为了兼容 OAuth2 密码模式，让 Swagger 右上角的 **Authorize** 按钮可以直接使用。登录请求的 `Content-Type` 是 `application/x-www-form-urlencoded`，字段名固定为 `username` 和 `password`；这里把 `username` 当作邮箱使用。不要用 JSON 调 `/auth/login`，会得到 422。
- 邮箱统一 `strip().lower()` 后再查询和保存。
- 邮箱是否存在先查一次是为了给用户友好的 409；但唯一索引才是并发情况下的最终保证。捕获 `IntegrityError` 后必须 `rollback()`，否则当前 Session 会处于不可继续使用的失败状态。
- 用户不存在时也做一次 dummy 校验，避免“邮箱不存在立刻返回、密码错误很慢返回”的明显时间差。它降低枚举风险，但**不能替代登录限流**。
- 返回同一个错误文案“邮箱或密码错误”，不要区分“用户不存在”和“密码错误”。

#### `app/controller/user_controller.py`

```python
"""Current-user endpoints."""

from fastapi import APIRouter

from app.dependencies import CurrentUser
from app.model.user import User
from app.schema.auth import UserRead

router = APIRouter(prefix="/users", tags=["用户"])


@router.get("/me", response_model=UserRead)
def read_me(current_user: CurrentUser) -> User:
    return current_user
```

### 5.6 注册路由并用 Swagger 走通

在 `app/routes.py` 中导入并挂载：

```python
from app.controller.auth_controller import router as auth_router
from app.controller.user_controller import router as user_router

# app = FastAPI(...) 之后
app.include_router(auth_router)
app.include_router(user_router)
```

重新启动（或等自动重载）：

```powershell
uv run uvicorn app.routes:app --reload --env-file .env
```

Swagger 验证顺序：

1. 展开 `POST /auth/register` → **Try it out**，发送：
   ```json
   {
     "email": "alice@example.com",
     "display_name": "Alice",
     "password": "correct-horse-battery"
   }
   ```
   应返回 201，`role` 为 `"member"`，响应里没有 `hashed_password`。
2. 再发一次相同请求 → 409；把密码改短到 7 位 → 422；多传 `"role": "owner"` → 422。
3. 展开 `POST /auth/login` → 填 `username=alice@example.com`、`password=correct-horse-battery` → 200，得到 `access_token`。
4. 点 Swagger 右上角 **Authorize**，把邮箱和密码填进去（不是填 token），确认后页面会调用 `/auth/login`。
5. 调用 `GET /users/me` → 200，返回 Alice；点了 Authorize 旁边的 **Logout** 再调用 → 401。

如果不使用 Swagger，登录和访问受保护接口的请求大致是：

```http
POST /auth/login HTTP/1.1
Content-Type: application/x-www-form-urlencoded

username=alice%40example.com&password=correct-horse-battery
```

```http
GET /users/me HTTP/1.1
Authorization: Bearer <上一步返回的 access_token>
```

### 5.7 401 与 403，以及认证的边界

- **401 Unauthorized**：没有登录、token 无效或过期、密码错误。响应带 `WWW-Authenticate: Bearer`。
- **403 Forbidden**：已确认你是谁，但你没权限做这件事。例如 Bob 是项目普通成员却想删除项目。
- 登录接口返回 200 + token，不是给浏览器设置 Cookie。本项目采用 Bearer token，前端需要自己保存并在后续请求里加上 `Authorization` 头。
- JWT 不能像数据库会话那样立刻在服务端撤销。30 分钟短有效期是这个学习项目的折中；正式产品还要考虑刷新令牌、撤销列表、登录限流、邮箱验证和密码找回。
- 浏览器端把 token 放在 `localStorage` 简单直接，但一旦页面存在 XSS，token 就可能被偷。生产环境通常更倾向 `HttpOnly + Secure + SameSite` Cookie，并配套 CSRF 防护、刷新机制；这超出本篇范围，先知道有风险与取舍。

### 5.8 本章验收

- [ ] 能注册、收到 201，并且响应中没有任何密码或哈希字段。
- [ ] 重复邮箱返回 409，密码错误返回 401，非法请求体返回 422。
- [ ] 登录后 `/users/me` 返回当前用户；无 token 或乱写 token 返回 401。
- [ ] 能解释 Argon2 哈希和 JWT 签名的区别。
- [ ] 能解释为什么 `/auth/login` 接收的是表单而不是 JSON。
- [ ] 能在不带 `.env` 启动时看懂 `SECRET_KEY` 的启动错误并知道如何修复。

**加餐练习**：用 Python 手动调用 `create_access_token(999, expires_delta=timedelta(seconds=-1))`，再请求 `/users/me`，确认得到 401。不要把这个 token 写进代码或日志。

<a id="ch6"></a>

## 第 6 章 实战：项目、成员与任务 API

**本章目标**：把前面学到的路由、Pydantic、依赖注入、ORM、迁移和认证组合成一个真正可协作的看板后端。预计 8～10 小时。这一章代码量最大，建议按“请求 / 响应模型 → Service → Controller → 用 Swagger 验证”的节奏分两三次完成，不要一口气全部敲完再调试。

### 6.1 先定接口与权限规则

#### 接口清单

| 方法     | 路径                                                   | 谁能调用             | 成功状态 |
| ------ | ---------------------------------------------------- | ---------------- | ---- |
| POST   | `/projects`                                          | 已登录用户            | 201  |
| GET    | `/projects?page=1&page_size=20`                      | 已登录用户，只返回自己参与的项目 | 200  |
| GET    | `/projects/{project_id}`                             | 项目成员             | 200  |
| PATCH  | `/projects/{project_id}`                             | 项目所有者            | 200  |
| DELETE | `/projects/{project_id}`                             | 项目所有者            | 204  |
| GET    | `/projects/{project_id}/members`                     | 项目成员             | 200  |
| POST   | `/projects/{project_id}/members`，体 `{"email":"..."}` | 项目所有者            | 201  |
| DELETE | `/projects/{project_id}/members/{user_id}`           | 项目所有者            | 204  |
| POST   | `/projects/{project_id}/tasks`                       | 项目成员             | 201  |
| GET    | `/projects/{project_id}/tasks`                       | 项目成员             | 200  |
| GET    | `/tasks/{task_id}`                                   | 所属项目的成员          | 200  |
| PATCH  | `/tasks/{task_id}`                                   | 所属项目的成员          | 200  |
| DELETE | `/tasks/{task_id}`                                   | 所属项目的成员          | 204  |

查询参数：

- 项目列表：`page`（默认 1，≥1）、`page_size`（默认 20，1～100）。
- 任务列表：除分页外，还支持 `status=todo|doing|done`、`priority=low|medium|high`、`q`（在标题和描述中做不区分大小写的模糊搜索，最长 100 字符）。

#### 权限模型

这里有两套不同的“角色”，不要混淆：

- `users.role`：平台级角色，目前注册一律写入 `member`，**暂不参与本项目鉴权**；它是为以后“平台管理员”预留的字段。
- `project_members.role`：项目内角色。创建者自动成为 `owner`，被邀请的成员是 `member`。所有权限判断看的是这个角色或 `Project.owner_id`。

规则：

1. 创建项目 → 同时插入创建者的 `owner` 成员关系，保证所有者也在成员表里。
2. 不是项目成员 → 项目、成员、任务相关接口统一返回 **404**，不泄露“这个项目存在但你没权限”。所有者操作也先过一次成员检查，再检查角色。
3. 是成员但不是所有者 → 修改 / 删除项目、添加 / 移除成员返回 **403**。
4. 所有项目成员都可以创建任务、修改任务、删除任务和查看任务列表；这是本项目为简化协作做的选择，真实产品可能要求“只能改自己创建或负责的任务”。
5. 创建或修改任务时，`assignee_id` 必须是当前项目成员，否则返回 **400**。
6. 所有者不能被移除；移除成员时，把该成员在本项目负责任务的 `assignee_id` 置空。
7. 删除项目会级联删除其成员关系和所有任务（ORM 的 `delete-orphan` 级联与数据库的 `ON DELETE CASCADE` 双重保障）。

### 6.2 项目与任务的 Pydantic 模型

#### `app/schema/project.py`

```python
"""Schemas for projects and project membership."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field, model_validator

from app.schema.enums import Role


class ProjectBase(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=2000)


class ProjectCreate(ProjectBase):
    pass


class ProjectUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=2000)

    @model_validator(mode="after")
    def reject_null_name(self) -> "ProjectUpdate":
        if "name" in self.model_fields_set and self.name is None:
            raise ValueError("name 不能为 null，不修改时请省略该字段")
        return self


class ProjectRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    description: str | None
    owner_id: int
    created_at: datetime
    updated_at: datetime


class ProjectPage(BaseModel):
    items: list[ProjectRead]
    total: int
    page: int
    page_size: int


class MemberAdd(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    email: EmailStr


class MemberRead(BaseModel):
    user_id: int
    email: EmailStr
    display_name: str
    role: Role
    joined_at: datetime
```

`ProjectUpdate` 的校验器解决 PATCH 的一个经典问题：请求体里的 `description: null` 表示“清空描述”，必须允许；`name: null` 却非法，因为项目必须有名字。通过 `self.model_fields_set` 可以区分“字段没传”和“字段明确传了 null”。

#### `app/schema/task.py`

```python
"""Schemas for task creation, updates, filtering, and responses."""

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.schema.enums import TaskPriority, TaskStatus


class TaskCreate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=2000)
    status: TaskStatus = TaskStatus.TODO
    priority: TaskPriority = TaskPriority.MEDIUM
    assignee_id: int | None = Field(default=None, ge=1)
    due_date: date | None = None


class TaskUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    title: str | None = Field(default=None, min_length=1, max_length=120)
    description: str | None = Field(default=None, max_length=2000)
    status: TaskStatus | None = None
    priority: TaskPriority | None = None
    assignee_id: int | None = Field(default=None, ge=1)
    due_date: date | None = None

    @model_validator(mode="after")
    def reject_null_required_fields(self) -> "TaskUpdate":
        for field in ("title", "status", "priority"):
            if field in self.model_fields_set and getattr(self, field) is None:
                raise ValueError(f"{field} 不能为 null，不修改时请省略该字段")
        return self


class TaskRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    project_id: int
    title: str
    description: str | None
    status: TaskStatus
    priority: TaskPriority
    assignee_id: int | None
    created_by_id: int
    due_date: date | None
    created_at: datetime
    updated_at: datetime


class TaskPage(BaseModel):
    items: list[TaskRead]
    total: int
    page: int
    page_size: int
```

`status` 和 `priority` 在数据库中是 `String(16)`，在 Pydantic 中是枚举。响应模型 `from_attributes=True` 会把 ORM 对象里的 `"todo"` 转成 `TaskStatus.TODO`，再序列化为 JSON 的 `"todo"`。写入数据库前，Service 用 `.value` 取字符串，避免数据库里出现枚举对象表示。

### 6.3 项目与成员：Service

新建 `app/service/__init__.py`（空文件即可），然后写 `app/service/project_service.py`。Service 负责权限、数据库读写和事务；Controller 只负责把 HTTP 参数传进来、把结果转成响应。

```python
"""Project and membership business rules."""

from fastapi import HTTPException, status
from sqlalchemy import func, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.model.project import Project, ProjectMember
from app.model.task import Task
from app.model.user import User
from app.schema.enums import Role
from app.schema.project import MemberAdd, MemberRead, ProjectCreate, ProjectUpdate


def _membership(db: Session, project_id: int, user_id: int) -> ProjectMember | None:
    return db.scalar(
        select(ProjectMember).where(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id,
        )
    )


def _require_owner(membership: ProjectMember) -> None:
    if membership.role != Role.OWNER.value:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="只有项目所有者可以执行此操作",
        )


def get_project_for_member(db: Session, project_id: int, user_id: int) -> Project:
    """Return a project only to its members; hide existence from everyone else."""
    project = db.get(Project, project_id)
    if project is None or _membership(db, project_id, user_id) is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="项目不存在")
    return project


def create_project(db: Session, user: User, payload: ProjectCreate) -> Project:
    project = Project(
        name=payload.name,
        description=payload.description,
        owner_id=user.id,
    )
    project.members.append(
        ProjectMember(user_id=user.id, role=Role.OWNER.value)
    )
    db.add(project)
    db.commit()
    db.refresh(project)
    return project


def list_projects(
    db: Session, user: User, page: int, page_size: int
) -> tuple[list[Project], int]:
    query = (
        select(Project)
        .join(ProjectMember, ProjectMember.project_id == Project.id)
        .where(ProjectMember.user_id == user.id)
    )
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    items = list(
        db.scalars(
            query.order_by(Project.id.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        ).all()
    )
    return items, total


def update_project(
    db: Session, project_id: int, user: User, payload: ProjectUpdate
) -> Project:
    project = get_project_for_member(db, project_id, user.id)
    membership = _membership(db, project_id, user.id)
    assert membership is not None
    _require_owner(membership)

    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(project, field, value)
    db.commit()
    db.refresh(project)
    return project


def delete_project(db: Session, project_id: int, user: User) -> None:
    project = get_project_for_member(db, project_id, user.id)
    membership = _membership(db, project_id, user.id)
    assert membership is not None
    _require_owner(membership)
    db.delete(project)
    db.commit()


def _member_read(member: ProjectMember, user: User) -> MemberRead:
    return MemberRead(
        user_id=user.id,
        email=user.email,
        display_name=user.display_name,
        role=Role(member.role),
        joined_at=member.joined_at,
    )


def list_members(db: Session, project_id: int, user: User) -> list[MemberRead]:
    get_project_for_member(db, project_id, user.id)
    rows = db.execute(
        select(ProjectMember, User)
        .join(User, User.id == ProjectMember.user_id)
        .where(ProjectMember.project_id == project_id)
        .order_by(ProjectMember.id)
    ).all()
    return [_member_read(member, member_user) for member, member_user in rows]


def add_member(
    db: Session, project_id: int, user: User, payload: MemberAdd
) -> MemberRead:
    get_project_for_member(db, project_id, user.id)
    membership = _membership(db, project_id, user.id)
    assert membership is not None
    _require_owner(membership)

    email = str(payload.email).strip().lower()
    new_user = db.scalar(select(User).where(User.email == email))
    if new_user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="该邮箱尚未注册"
        )
    if _membership(db, project_id, new_user.id) is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="该用户已在项目中"
        )

    member = ProjectMember(
        project_id=project_id, user_id=new_user.id, role=Role.MEMBER.value
    )
    db.add(member)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT, detail="该用户已在项目中"
        ) from None
    db.refresh(member)
    return _member_read(member, new_user)


def remove_member(db: Session, project_id: int, user: User, member_user_id: int) -> None:
    get_project_for_member(db, project_id, user.id)
    membership = _membership(db, project_id, user.id)
    assert membership is not None
    _require_owner(membership)

    target = _membership(db, project_id, member_user_id)
    if target is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="成员不存在"
        )
    if target.role == Role.OWNER.value or member_user_id == user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="不能移除项目所有者",
        )

    # 被移除的人不能再作为该项目任务的负责人。
    db.execute(
        update(Task)
        .where(Task.project_id == project_id, Task.assignee_id == member_user_id)
        .values(assignee_id=None)
    )
    db.delete(target)
    db.commit()
```

读代码时的重点：

- **权限检查顺序**：先 `get_project_for_member` 确认调用者是成员，否则统一 404；再 `_require_owner` 区分成员和所有者，返回 403。`assert membership is not None` 只是让类型检查器放心，不是安全边界。
- 创建项目时使用关系 `project.members.append(...)`，SQLAlchemy 会在同一个事务里先插入项目、再插入 owner 成员关系，然后一起提交。
- `db.scalar(select(func.count()).select_from(query.subquery()))` 复用筛选条件统计总数；分页查询和计数必须使用同一组条件，否则 `total` 和 `items` 会对不上。
- `db.get(Project, project_id)` 按主键取对象；找不到返回 `None`，不是抛异常。
- 添加成员时如果两个请求同时通过“是否已在项目中”的检查，唯一索引会拒绝第二次插入；捕获 `IntegrityError` 并回滚后返回 409。
- 移除成员前，把该成员在本项目负责任务的 `assignee_id` 置空，再删除成员关系；两步在同一个 Session 提交里。
- 这个项目选择在 Service 中直接抛 `HTTPException`，简单直接。大型项目可以改为抛领域异常，在全局 exception handler 中统一映射到 HTTP 状态码，让 Service 完全不依赖 FastAPI。

### 6.4 项目与成员：Controller

新建 `app/controller/project_controller.py`：

```python
"""Project and membership HTTP endpoints."""

from typing import Annotated

from fastapi import APIRouter, Query, Response, status

from app.dependencies import CurrentUser, DBSession
from app.schema.project import (
    MemberAdd,
    MemberRead,
    ProjectCreate,
    ProjectPage,
    ProjectRead,
    ProjectUpdate,
)
from app.service import project_service

router = APIRouter(prefix="/projects", tags=["项目"])


@router.post("", response_model=ProjectRead, status_code=status.HTTP_201_CREATED)
def create_project(
    payload: ProjectCreate, db: DBSession, current_user: CurrentUser
):
    return project_service.create_project(db, current_user, payload)


@router.get("", response_model=ProjectPage)
def list_projects(
    db: DBSession,
    current_user: CurrentUser,
    page: Annotated[int, Query(ge=1)] = 1,
    page_size: Annotated[int, Query(ge=1, le=100)] = 20,
):
    items, total = project_service.list_projects(db, current_user, page, page_size)
    return ProjectPage(items=items, total=total, page=page, page_size=page_size)


@router.get("/{project_id}", response_model=ProjectRead)
def get_project(project_id: int, db: DBSession, current_user: CurrentUser):
    return project_service.get_project_for_member(db, project_id, current_user.id)


@router.patch("/{project_id}", response_model=ProjectRead)
def update_project(
    project_id: int,
    payload: ProjectUpdate,
    db: DBSession,
    current_user: CurrentUser,
):
    return project_service.update_project(db, project_id, current_user, payload)


@router.delete(
    "/{project_id}", status_code=status.HTTP_204_NO_CONTENT, response_class=Response
)
def delete_project(project_id: int, db: DBSession, current_user: CurrentUser) -> Response:
    project_service.delete_project(db, project_id, current_user)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/{project_id}/members", response_model=list[MemberRead])
def list_members(project_id: int, db: DBSession, current_user: CurrentUser):
    return project_service.list_members(db, project_id, current_user)


@router.post(
    "/{project_id}/members",
    response_model=MemberRead,
    status_code=status.HTTP_201_CREATED,
)
def add_member(
    project_id: int,
    payload: MemberAdd,
    db: DBSession,
    current_user: CurrentUser,
):
    return project_service.add_member(db, project_id, current_user, payload)


@router.delete(
    "/{project_id}/members/{user_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def remove_member(
    project_id: int, user_id: int, db: DBSession, current_user: CurrentUser
) -> Response:
    project_service.remove_member(db, project_id, current_user, user_id)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
```

几个语法点：

- 路径参数 `project_id: int` 来自 URL；不传或传非整数会自动返回 422。
- `page: Annotated[int, Query(ge=1)] = 1` 表示查询参数下界为 1；`page_size` 上限 100，避免客户端一次拉取海量数据。
- 删除接口需要返回空响应体。可以只返回 `Response(status_code=204)`，同时用 `response_class=Response` 和 `status_code=204` 声明；否则 FastAPI 可能尝试为默认响应模型生成 JSON，导致 204 响应带 body 的运行时错误。**204 响应一定不要有 body。**
- Controller 中的参数顺序：没有默认值的 `db`、`current_user` 放在带默认值的 `page`、`page_size` 前面；Python 不允许普通参数排在默认参数之后。

### 6.5 任务：Service

新建 `app/service/task_service.py`：

```python
"""Task business rules, filtering, and pagination."""

from enum import Enum

from fastapi import HTTPException, status
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.model.project import ProjectMember
from app.model.task import Task
from app.model.user import User
from app.schema.enums import TaskPriority, TaskStatus
from app.schema.task import TaskCreate, TaskPage, TaskUpdate
from app.service import project_service


def _get_task_and_membership(
    db: Session, task_id: int, user_id: int
) -> tuple[Task, ProjectMember]:
    task = db.get(Task, task_id)
    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="任务不存在")
    membership = db.scalar(
        select(ProjectMember).where(
            ProjectMember.project_id == task.project_id,
            ProjectMember.user_id == user_id,
        )
    )
    # 非项目成员不应通过任务接口知道任务是否存在。
    if membership is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="任务不存在")
    return task, membership


def _ensure_assignee_is_member(db: Session, project_id: int, user_id: int) -> None:
    member_id = db.scalar(
        select(ProjectMember.id).where(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id,
        )
    )
    if member_id is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="负责人必须是项目成员",
        )


def create_task(
    db: Session, project_id: int, user: User, payload: TaskCreate
) -> Task:
    project = project_service.get_project_for_member(db, project_id, user.id)
    if payload.assignee_id is not None:
        _ensure_assignee_is_member(db, project_id, payload.assignee_id)

    task = Task(
        project_id=project.id,
        title=payload.title,
        description=payload.description,
        status=payload.status.value,
        priority=payload.priority.value,
        assignee_id=payload.assignee_id,
        created_by_id=user.id,
        due_date=payload.due_date,
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def list_tasks(
    db: Session,
    project_id: int,
    user: User,
    *,
    page: int,
    page_size: int,
    status_filter: TaskStatus | None,
    priority: TaskPriority | None,
    q: str | None,
) -> TaskPage:
    project_service.get_project_for_member(db, project_id, user.id)
    conditions = [Task.project_id == project_id]
    if status_filter is not None:
        conditions.append(Task.status == status_filter.value)
    if priority is not None:
        conditions.append(Task.priority == priority.value)
    if q and q.strip():
        pattern = f"%{q.strip()}%"
        conditions.append(or_(Task.title.ilike(pattern), Task.description.ilike(pattern)))

    query = select(Task).where(*conditions)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    items = list(
        db.scalars(
            query.order_by(Task.created_at.desc(), Task.id.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        ).all()
    )
    return TaskPage(items=items, total=total, page=page, page_size=page_size)


def get_task(db: Session, task_id: int, user: User) -> Task:
    task, _ = _get_task_and_membership(db, task_id, user.id)
    return task


def update_task(db: Session, task_id: int, user: User, payload: TaskUpdate) -> Task:
    task, _ = _get_task_and_membership(db, task_id, user.id)
    data = payload.model_dump(exclude_unset=True)
    if "assignee_id" in data and data["assignee_id"] is not None:
        _ensure_assignee_is_member(db, task.project_id, data["assignee_id"])

    for field, value in data.items():
        if isinstance(value, Enum):
            value = value.value
        setattr(task, field, value)
    db.commit()
    db.refresh(task)
    return task


def delete_task(db: Session, task_id: int, user: User) -> None:
    task, _ = _get_task_and_membership(db, task_id, user.id)
    db.delete(task)
    db.commit()
```

逐段理解：

- `_get_task_and_membership` 先按主键取任务，再查当前用户是否为任务所属项目的成员。任务不存在和非成员访问都抛同样的 404，调用方无法通过状态码区分。
- `_ensure_assignee_is_member` 在创建和修改任务时复用：只允许把任务指派给项目成员；把 `assignee_id` 设为 `null` 是合法的“取消指派”。
- `create_task` 使用 `project.id` 写入 `project_id`，使用 `created_by_id=user.id` 记录创建者；其余枚举用 `.value` 存成普通字符串。
- `list_tasks` 先验证成员身份，再动态拼 `conditions`。所有条件都用 SQLAlchemy 表达式和参数绑定，**没有用 f-string 拼 SQL**，所以搜索词中的引号不会造成 SQL 注入。
- 分页使用 `offset = (page - 1) * page_size`、`limit = page_size`；排序使用 `created_at DESC, id DESC`，加 `id` 是为了同一秒创建的任务也有稳定顺序。`total` 是未分页前的总数。
- `q` 搜索使用 `ilike`，在 SQLite 和 MySQL 常见排序规则下是不区分大小写的模糊匹配。`%`、`_` 是 SQL 通配符；如果需要把用户输入的它们当字面字符，需要进一步做转义，这是可以留到进阶处理的点。
- PATCH 更新：`payload.model_dump(exclude_unset=True)` 只拿客户端明确提交的字段；`TaskUpdate` 的校验器已经阻止把 `title`、`status`、`priority` 设为 `null`。枚举值在写入前转回字符串，`date` 对象直接交给 SQLAlchemy。
- **注意事务边界**：Service 内部 `db.commit()` 成功后，若还有后续错误，已经提交的更改不会自动回滚。这里每个 Service 只做一个完整的业务动作，提交后只做不会失败的 `db.refresh`/返回；更复杂的多步骤写操作要合并成一次提交。

### 6.6 任务：Controller

新建 `app/controller/task_controller.py`：

```python
"""Task HTTP endpoints."""

from typing import Annotated

from fastapi import APIRouter, Query, Response, status

from app.dependencies import CurrentUser, DBSession
from app.schema.enums import TaskPriority, TaskStatus
from app.schema.task import TaskCreate, TaskPage, TaskRead, TaskUpdate
from app.service import task_service

router = APIRouter(tags=["任务"])


@router.post(
    "/projects/{project_id}/tasks",
    response_model=TaskRead,
    status_code=status.HTTP_201_CREATED,
)
def create_task(
    project_id: int,
    payload: TaskCreate,
    db: DBSession,
    current_user: CurrentUser,
):
    return task_service.create_task(db, project_id, current_user, payload)


@router.get("/projects/{project_id}/tasks", response_model=TaskPage)
def list_tasks(
    project_id: int,
    db: DBSession,
    current_user: CurrentUser,
    page: Annotated[int, Query(ge=1)] = 1,
    page_size: Annotated[int, Query(ge=1, le=100)] = 20,
    status_filter: Annotated[TaskStatus | None, Query(alias="status")] = None,
    priority: Annotated[TaskPriority | None, Query()] = None,
    q: Annotated[str | None, Query(min_length=1, max_length=100)] = None,
):
    return task_service.list_tasks(
        db,
        project_id,
        current_user,
        page=page,
        page_size=page_size,
        status_filter=status_filter,
        priority=priority,
        q=q,
    )


@router.get("/tasks/{task_id}", response_model=TaskRead)
def get_task(task_id: int, db: DBSession, current_user: CurrentUser):
    return task_service.get_task(db, task_id, current_user)


@router.patch("/tasks/{task_id}", response_model=TaskRead)
def update_task(
    task_id: int,
    payload: TaskUpdate,
    db: DBSession,
    current_user: CurrentUser,
):
    return task_service.update_task(db, task_id, current_user, payload)


@router.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    response_class=Response,
)
def delete_task(task_id: int, db: DBSession, current_user: CurrentUser) -> Response:
    task_service.delete_task(db, task_id, current_user)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
```

特别注意任务列表接口的参数名：Python 参数叫 `status_filter`，因为如果用 `status`，会遮蔽前面导入的 `fastapi.status` 模块；而 `Query(alias="status")` 让 URL 查询参数仍叫 `status`：

```http
GET /projects/1/tasks?status=todo&priority=high&q=API&page=1&page_size=20
```

如果你更想直接用 `status` 作参数名，可以把导入改成 `from fastapi import status as http_status`，再统一使用 `http_status.HTTP_...`。两种写法都行，关键是别让局部变量名和模块名打架。

### 6.7 组装所有路由

修改 `app/routes.py`，导入并挂载项目与任务路由。此时文件应包含（第 8 章还会加 CORS 配置）：

```python
from app.controller.auth_controller import router as auth_router
from app.controller.health_controller import router as health_router
from app.controller.project_controller import router as project_router
from app.controller.task_controller import router as task_router
from app.controller.user_controller import router as user_router

# app = FastAPI(...) 之后
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(project_router)
app.include_router(task_router)
```

保存后终端可能有自动重载，若出现导入错误就看第一条 traceback 指向哪个文件。也可以先做一次导入自检：

```powershell
uv run --env-file .env python -c "from app.routes import app; print(len(app.routes), 'routes')"
```

### 6.8 用 Swagger 走完协作流程

准备两个新邮箱，依次操作：

1. 注册 Alice（`alice@example.com`）和 Bob（`bob@example.com`）；登录 Alice，点 Authorize 用 Alice 的邮箱密码授权。
2. Alice 调 `POST /projects`：`{"name":"TaskFlow 上线","description":"第一版"}` → 记住返回的 `project_id`。
3. Alice 调 `GET /projects` → `total` 至少为 1，`items[0].owner_id` 是自己的 ID。
4. Alice 调 `POST /projects/{project_id}/members`，体 `{"email":"bob@example.com"}` → 201，角色 `member`；再发一次 → 409；发不存在的邮箱 → 404。
5. Alice 调 `POST /projects/{project_id}/tasks`：
   ```json
   {
     "title": "实现任务筛选",
     "description": "按状态、优先级和关键字查询",
     "priority": "high",
     "assignee_id": 2,
     "due_date": "2027-01-15"
   }
   ```
   注意把 `assignee_id` 换成 Bob 的实际用户 ID。创建成功返回 201，默认 `status` 是 `"todo"`。
6. Alice 再建一个标题不同的任务，例如 `{"title":"写接口文档","priority":"low"}`。调 `GET /projects/{project_id}/tasks?priority=high&q=筛选` → 只返回第一个任务；调 `?page=2&page_size=1` → `total` 是 2、只返回 1 条。
7. 点 Authorize 换 Bob 登录。Bob 调 `GET /projects` 应看到同一个项目；调 `POST /projects/{project_id}/members` 加成员 → **403**；调 `DELETE /projects/{project_id}` → **403**；调 `PATCH /projects/{project_id}` → **403**。
8. Bob 调 `PATCH /tasks/{task_id}`，体 `{"status":"done","due_date":null}` → 200，状态变 `done`、截止日期清空、标题不变。再试 `{"title":null}` → 422；试把 `assignee_id` 改成非成员的 Charlie 的 ID → 400。
9. 注册 Charlie（`charlie@example.com`），不邀请他加入。用 Charlie 登录后调 `GET /projects/{project_id}` 或 `GET /tasks/{task_id}` → 都是 **404**。
10. 换回 Alice，调 `DELETE /projects/{project_id}/members/{Bob 的 ID}` → 204。此时 Bob 原本负责的任务 `assignee_id` 已变成 `null`；Bob 再访问项目或任务 → 404。
11. Alice 调 `DELETE /tasks/{task_id}` → 204，再 `DELETE /projects/{project_id}` → 204；之后 `GET /projects/{project_id}` → 404。

**检查一下**：第 8 步中 Bob 是项目成员，所以修改任务成功是符合规则的；第 10 步之后才失去访问权，所以同一请求从 200 变成 404 是预期行为。若你的结果不同，先检查当时用 Authorize 登录的是谁。

### 6.9 本章验收

- [ ] Swagger 中所有接口都出现在“认证”“用户”“项目”“任务”分组里。
- [ ] 能完成上面的双用户协作流程，关键状态码为 201/200/204/400/401/403/404/409/422。
- [ ] 能解释为什么非成员访问项目返回 404，而不是 403。
- [ ] 能解释 `ProjectUpdate` 和 `TaskUpdate` 的 `model_validator` 在解决什么问题。
- [ ] 能解释成员被移除后，他负责的任务为什么不会留下无效的 `assignee_id`。
- [ ] 能说出页面列表接口的 `total` 和 `page_size` 分别告诉前端什么。

**常见卡点**：

- `422` 且 `loc` 指向 `username`：登录接口用了 JSON，改成表单字段 `username`、`password`。
- `get_project`、成员、任务全返回 404：确认已经创建项目且当前用户在成员表中；Swagger 换账号后重新 Authorize。
- `ImportError: cannot import name 'project_service'`：确认 `app/service/__init__.py` 存在且文件名拼写正确。
- `sqlite3.OperationalError: no such table`：没有带 `--env-file .env` 启动，或迁移没有执行，应用连到了另一个库。先 `status`，再确认命令的工作目录和 `.env`。
- 删除任务/项目时 `Response` 相关错误：确认 204 接口返回的是 `Response(status_code=204)`，不要返回 `None` 却让 FastAPI 自动生成默认 JSON 响应。

**加餐练习**：为任务列表增加 `assignee_id` 查询参数，或者增加 `GET /tasks/mine` 返回当前用户负责的所有任务。先写 Pydantic 校验 / Query 声明，再改 Service 条件和 Controller。

<a id="ch7"></a>

## 第 7 章 测试：用自动化守住规则

**本章目标**：用 pytest 自动走通认证与核心协作流程，避免每次改代码都靠手工点击。预计 3～4 小时。

### 7.1 安装测试依赖

```powershell
uv add --dev pytest httpx2
```

`TestClient` 基于 HTTPX 驱动 ASGI 应用，不需要真的占用 8000 端口，也不需要手动启动 Uvicorn。当前版本的 Starlette 使用 `httpx2` 包（旧版本使用 `httpx`）；如果你的环境提示 `ModuleNotFoundError: No module named 'httpx'`，执行 `uv add --dev httpx`，或者干脆同时安装两者。不要被安装名困住，`TestClient` 能正常导入才是目的。

测试数据目录同样不应提交；起步仓库的 `.gitignore` 已包含 `.test-data/`，若你的副本没有，请补上：

```gitignore
# Tests
.test-data/
```

### 7.2 测试夹具：独立数据库、每个用例清表

新建 `tests/conftest.py`。关键顺序是：**在导入任何 `app.*` 模块之前设置环境变量**。因为 `app/config/sqlalchemy_connection.py` 在导入时就会创建全局 `engine`，之后再改 `DATABASE_URL` 已经晚了。

```python
"""Test configuration: use a temporary SQLite database and reset rows per test."""

import os
import shutil
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete

_test_dir = Path(__file__).resolve().parent.parent / ".test-data"
if _test_dir.exists():
    shutil.rmtree(_test_dir)
_test_dir.mkdir()
os.environ["DATABASE_URL"] = f"sqlite:///{(_test_dir / 'test.db').as_posix()}"
os.environ["SECRET_KEY"] = "test-only-secret-key-at-least-32-characters-long"
os.environ["ACCESS_TOKEN_EXPIRE_MINUTES"] = "30"
os.environ["CORS_ORIGINS"] = "http://localhost:5173"

from app.config.sqlalchemy_connection import engine  # noqa: E402
from app.database.migrator import migrate  # noqa: E402
from app.model.project import Project, ProjectMember  # noqa: E402
from app.model.task import Task  # noqa: E402
from app.model.user import User  # noqa: E402
from app.routes import app  # noqa: E402

migrate()


@pytest.fixture(scope="session")
def client():
    with TestClient(app) as test_client:
        yield test_client
    engine.dispose()
    shutil.rmtree(_test_dir, ignore_errors=True)


@pytest.fixture(autouse=True)
def clean_database():
    with engine.begin() as connection:
        for table in (
            Task.__table__,
            ProjectMember.__table__,
            Project.__table__,
            User.__table__,
        ):
            connection.execute(delete(table))
    yield
```

这段配置做了四件事：

1. 使用项目根目录下的 `.test-data/test.db`，而不是开发用的 `dev.db`。每次开始测试前重建目录，测试结束后清理。
2. 在导入应用模块之前设置测试专用的 `DATABASE_URL`、`SECRET_KEY` 等环境变量，避免依赖 `.env` 的内容。
3. 导入 `app` 后执行一次 `migrate()`，让测试库拥有和真实库一样的表结构。这样测试也能间接发现迁移与模型不一致的问题。
4. `client` 是会话级 fixture，整个测试会话复用一个 `TestClient`；`clean_database` 是每个测试函数前后自动运行，按外键依赖顺序清空业务表，让每个用例从空数据库开始。测试夹具本身不测试并发，别把生产数据指给它。

> 如果直接在函数里 `from app.routes import app`，上面的环境变量可能已经太晚。把环境设置和导入放在 `conftest.py` 顶层是常见做法，`# noqa: E402` 只是告诉 ruff “这里故意在设置环境后再导入”。

### 7.3 编写端到端用例

新建 `tests/test_api.py`：

```python
"""End-to-end API tests for the core TaskFlow flows."""

from fastapi.testclient import TestClient


def register(client: TestClient, email: str, display_name: str) -> dict:
    response = client.post(
        "/auth/register",
        json={
            "email": email,
            "display_name": display_name,
            "password": "correct-horse-battery",
        },
    )
    assert response.status_code == 201, response.text
    return response.json()


def login(client: TestClient, email: str) -> dict:
    response = client.post(
        "/auth/login",
        data={"username": email, "password": "correct-horse-battery"},
    )
    assert response.status_code == 200, response.text
    return {"Authorization": f"Bearer {response.json()['access_token']}"}


def test_health_and_openapi(client: TestClient):
    assert client.get("/health").json() == {"status": "ok"}
    schema = client.get("/openapi.json").json()
    assert "/auth/login" in schema["paths"]
    assert "/projects/{project_id}/tasks" in schema["paths"]


def test_register_login_and_me(client: TestClient):
    user = register(client, "Ada@Example.com", "Ada")
    assert user["email"] == "ada@example.com"
    assert user["role"] == "member"
    assert "hashed_password" not in user

    duplicate = client.post(
        "/auth/register",
        json={
            "email": "ada@example.com",
            "display_name": "Another Ada",
            "password": "correct-horse-battery",
        },
    )
    assert duplicate.status_code == 409

    short_password = client.post(
        "/auth/register",
        json={"email": "x@example.com", "display_name": "X", "password": "123"},
    )
    assert short_password.status_code == 422
    extra_field = client.post(
        "/auth/register",
        json={
            "email": "y@example.com",
            "display_name": "Y",
            "password": "correct-horse-battery",
            "role": "owner",
        },
    )
    assert extra_field.status_code == 422

    wrong_password = client.post(
        "/auth/login",
        data={"username": "ada@example.com", "password": "wrong-password"},
    )
    assert wrong_password.status_code == 401
    assert client.get("/users/me").status_code == 401
    assert client.get("/users/me", headers={"Authorization": "Bearer not-a-jwt"}).status_code == 401

    headers = login(client, "ada@example.com")
    me = client.get("/users/me", headers=headers)
    assert me.status_code == 200
    assert me.json()["display_name"] == "Ada"


def test_projects_members_and_tasks(client: TestClient):
    alice = register(client, "alice@example.com", "Alice")
    bob = register(client, "bob@example.com", "Bob")
    register(client, "charlie@example.com", "Charlie")
    alice_headers = login(client, "alice@example.com")
    bob_headers = login(client, "bob@example.com")
    charlie_headers = login(client, "charlie@example.com")

    created = client.post(
        "/projects",
        headers=alice_headers,
        json={"name": "  TaskFlow  ", "description": "学习项目"},
    )
    assert created.status_code == 201, created.text
    project = created.json()
    project_id = project["id"]
    assert project["name"] == "TaskFlow"
    assert project["owner_id"] == alice["id"]

    assert client.get(f"/projects/{project_id}", headers=bob_headers).status_code == 404
    assert client.get("/projects", headers=bob_headers).json()["total"] == 0
    assert (
        client.post(
            f"/projects/{project_id}/members",
            headers=bob_headers,
            json={"email": "charlie@example.com"},
        ).status_code
        == 404
    )

    added = client.post(
        f"/projects/{project_id}/members",
        headers=alice_headers,
        json={"email": "bob@example.com"},
    )
    assert added.status_code == 201, added.text
    assert added.json()["role"] == "member"
    assert (
        client.post(
            f"/projects/{project_id}/members",
            headers=alice_headers,
            json={"email": "bob@example.com"},
        ).status_code
        == 409
    )
    assert client.get("/projects", headers=bob_headers).json()["total"] == 1
    assert (
        client.patch(
            f"/projects/{project_id}", headers=bob_headers, json={"name": "Hacked"}
        ).status_code
        == 403
    )

    forbidden_assignee = client.post(
        f"/projects/{project_id}/tasks",
        headers=bob_headers,
        json={"title": "Invalid assignee", "assignee_id": charlie["id"]},
    )
    assert forbidden_assignee.status_code == 400

    first = client.post(
        f"/projects/{project_id}/tasks",
        headers=bob_headers,
        json={
            "title": "搭建 API",
            "description": "先完成注册登录",
            "priority": "high",
            "assignee_id": bob["id"],
            "due_date": "2027-01-15",
        },
    )
    assert first.status_code == 201, first.text
    first_task = first.json()
    assert first_task["status"] == "todo"
    assert first_task["created_by_id"] == bob["id"]

    second = client.post(
        f"/projects/{project_id}/tasks",
        headers=alice_headers,
        json={"title": "Write docs", "priority": "low"},
    )
    assert second.status_code == 201

    filtered = client.get(
        f"/projects/{project_id}/tasks",
        headers=bob_headers,
        params={"status": "todo", "priority": "high", "q": "注册"},
    )
    assert filtered.status_code == 200, filtered.text
    assert filtered.json()["total"] == 1
    assert filtered.json()["items"][0]["title"] == "搭建 API"

    page = client.get(
        f"/projects/{project_id}/tasks",
        headers=bob_headers,
        params={"page": 2, "page_size": 1},
    ).json()
    assert page["total"] == 2
    assert page["page"] == 2
    assert page["page_size"] == 1
    assert len(page["items"]) == 1

    task_id = first_task["id"]
    updated = client.patch(
        f"/tasks/{task_id}",
        headers=bob_headers,
        json={"status": "done", "due_date": None},
    )
    assert updated.status_code == 200, updated.text
    assert updated.json()["status"] == "done"
    assert updated.json()["due_date"] is None
    assert updated.json()["title"] == "搭建 API"

    assert (
        client.patch(
            f"/tasks/{task_id}", headers=bob_headers, json={"title": None}
        ).status_code
        == 422
    )
    assert (
        client.patch(
            f"/tasks/{task_id}",
            headers=bob_headers,
            json={"assignee_id": charlie["id"]},
        ).status_code
        == 400
    )
    assert (
        client.get(
            f"/projects/{project_id}/tasks", headers=charlie_headers
        ).status_code
        == 404
    )

    assert (
        client.delete(
            f"/projects/{project_id}/members/{alice['id']}", headers=alice_headers
        ).status_code
        == 400
    )
    removed = client.delete(
        f"/projects/{project_id}/members/{bob['id']}", headers=alice_headers
    )
    assert removed.status_code == 204
    assert client.get(f"/tasks/{task_id}", headers=bob_headers).status_code == 404
    after_removal = client.get(f"/tasks/{task_id}", headers=alice_headers).json()
    assert after_removal["assignee_id"] is None

    assert (
        client.delete(f"/tasks/{second.json()['id']}", headers=alice_headers).status_code
        == 204
    )
    assert (
        client.delete(f"/projects/{project_id}", headers=alice_headers).status_code
        == 204
    )
    assert client.get(f"/projects/{project_id}", headers=alice_headers).status_code == 404
```

这一章先跑通这三个用例；第 8 章配置好 CORS 后，会再补一个预检测试，届时总数会变成 4 个。

### 7.4 运行测试

```powershell
uv run pytest -q
```

预期输出末尾：

```text
3 passed
```

如果失败，读 pytest 的断言输出：哪一行、期望什么、实际收到的 `status_code` 或 JSON 是什么。先只修第一个失败的用例；后面的失败经常是第一个导致的数据状态问题。注意测试里的 `charlie` 只注册但没加入项目，它访问任务列表返回 404 是权限设计的一部分，不是测试写错了。

这些测试覆盖了什么：

- 可访问性与基础契约：`/health`、OpenAPI 关键路径存在。
- 认证：邮箱归一化、重复注册 409、密码长度与多余字段 422、错误密码 401、无效 token 401。
- 项目与成员：所有者自动入组、非成员不可见、重复添加 409、普通成员不能改项目或管理成员。
- 任务：负责人必须是成员（400）、默认状态、筛选、搜索、分页、部分更新、不可把必填字段置空。
- 清理：成员被移除后任务负责人清空且旧成员失去访问权；删除任务/项目返回 204。

还没有覆盖的部分：并发注册竞争、token 到期、MySQL 与 SQLite 的差异、完整前端浏览器交互、压力与安全测试。这些不是“测试写完就万事大吉”，而是下一阶段的测试清单。

### 7.5 让错误处理有章法

- 参数和请求体错误交给 FastAPI，返回 422；不要自己手写重复校验。
- 业务规则不满足用 `HTTPException`：400（如负责人不是成员、不能移除所有者）、401/403、404、409 等。错误信息可以给用户看，但不要泄露 SQL、内部路径或堆栈。
- 未捕获异常在 `DEBUG=false` 时只返回 500 Internal Server Error；开发时看终端 traceback，生产环境把日志接入集中式日志系统。不要把 `DEBUG=true` 带到公网。
- 任何 `flush`/`commit` 抛出的数据库异常，都必须先 `rollback()` 再决定给客户端返回什么；否则后续查询可能报“当前事务已失败”。例如注册时用唯一索引兜底并发冲突就是标准写法。
- 如果想统一所有业务错误的 JSON 结构，可以在应用级别注册 `@app.exception_handler(...)`，让 Controller 抛自定义异常；这是 Service 与 HTTP 解耦的下一步，当前直接抛 `HTTPException` 更易读。

### 7.6 本章验收

- [ ] `uv run pytest -q` 全部通过。
- [ ] 临时把 `ProjectMember.role == "owner"` 的判断改坏，确认至少有一个测试失败；再改回来。
- [ ] 能解释为什么必须在导入 `app.*` 之前设置测试环境变量。
- [ ] 能解释 `client` 和 `clean_database` 两个 fixture 的职责区别。
- [ ] 能说出至少三个当前测试没覆盖、上线前值得补的场景。

**加餐练习**：增加一个用例验证“过期 token 返回 401”。可以调用 `create_access_token(user_id, expires_delta=timedelta(seconds=-1))` 生成一个已经过期的 token，构造 `Authorization: Bearer ...` 请求；同时记得这是一个测试专用技巧。

<a id="ch8"></a>

## 第 8 章 对接前端：CORS、类型生成与请求封装

**本章目标**：让本地前端能安全地跨端口调用 API，并通过 OpenAPI 自动获得类型，减少手写接口类型。预计 3～4 小时。

### 8.1 完成最终的后端配置

当前 `app/config/app.py` 还只有 `APP_NAME` 和 `DEBUG`。把它补充成下面这样（`CORS_ORIGINS` 是从逗号分隔的环境变量解析出的白名单）：

```python
"""Application configuration read from environment variables."""

import os

APP_NAME: str = os.getenv("APP_NAME", "fastapiproject")
DEBUG: bool = os.getenv("DEBUG", "false").lower() in {"1", "true", "yes"}
CORS_ORIGINS: list[str] = [
    origin.strip()
    for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]
```

在 `.env` 和 `.env.example` 都加上（`.env.example` 用开发默认值即可）：

```dotenv
CORS_ORIGINS=http://localhost:5173
```

如果你用 `127.0.0.1:5173` 打开 Vite，浏览器会把它视为与 `localhost:5173` **不同的源**，要写进白名单，例如：

```dotenv
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

新建 `app/controller/health_controller.py`：

```python
"""Service health endpoint."""

from fastapi import APIRouter

router = APIRouter(tags=["系统"])


@router.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
```

把 `app/routes.py` 替换为下面这份清晰的最终版本。它合并了前面所有路由，并把第 1 章临时写在 `routes.py` 的 `/health` 移到 `health_controller`；`/hello` 保留基础版本。如果你不再需要第 3 章的练习路由，直接不导入、不挂载它即可；生产版本建议删除 `practice_controller.py`。

```python
"""Application entry point and router registration."""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config.app import APP_NAME, CORS_ORIGINS, DEBUG
from app.controller.auth_controller import router as auth_router
from app.controller.health_controller import router as health_router
from app.controller.home_controller import HomeController
from app.controller.project_controller import router as project_router
from app.controller.task_controller import router as task_router
from app.controller.user_controller import router as user_router

app = FastAPI(title=APP_NAME, debug=DEBUG)
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(health_router)
app.include_router(auth_router)
app.include_router(user_router)
app.include_router(project_router)
app.include_router(task_router)

home_controller = HomeController()


@app.get("/", tags=["示例"])
def root() -> dict[str, str]:
    return home_controller.index()


@app.get("/hello/{name}", tags=["示例"])
def say_hello_world(name: str) -> dict[str, str]:
    return {"message": f"Hello {name}"}
```

重启后端并再次运行测试：

```powershell
uv run uvicorn app.routes:app --reload --env-file .env
# 另开一个终端
uv run pytest -q
```

### 8.2 CORS 到底是给谁用的

CORS 是浏览器的安全机制，不是后端鉴权。当前端在 `http://localhost:5173`、API 在 `http://127.0.0.1:8000` 时，协议、主机、端口三者有任一不同就是跨源。浏览器会：

1. 对带 `Authorization` 或 `Content-Type: application/json` 的非简单请求，先发一个 `OPTIONS` 预检请求。
2. 检查响应头是否允许当前源、方法和请求头；允许后才发真正的请求。
3. 不允许时，后端可能已经收到并处理了请求（对于简单请求），但浏览器不让前端 JavaScript 读取响应。

所以：

- 用 Postman、PowerShell `Invoke-RestMethod` 或 `curl` 调得通，不代表浏览器调得通；CORS 只影响浏览器中的跨源请求。
- `allow_origins` 写明确的前端地址，生产环境不要用 `["*"]` 搭 `allow_credentials=True`。
- `allow_methods=["*"]`、`allow_headers=["*"]` 对学习项目够用；生产环境可按实际使用收窄。
- 如果前端用 Vite，可以在 `vite.config.ts` 配代理，让浏览器只访问同源的 `/api`，开发时不用跨源。但生产环境通常由 Nginx / Caddy 把 `/api` 转发到后端，或后端和前端部署在同一域名下。不要把“开发代理”当成生产方案。

可选的 Vite 代理示例（和直接填 `VITE_API_BASE` 二选一，不要同时混用）：

```ts
// vite.config.ts
import { defineConfig } from "vite";

export default defineConfig({
  server: {
    proxy: {
      "/api": {
        target: "http://127.0.0.1:8000",
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ""),
      },
    },
  },
});
```

在 `tests/test_api.py` 末尾补上 CORS 预检测试，然后运行 `uv run pytest -q`：

```python
def test_cors_preflight(client: TestClient):
    response = client.options(
        "/projects",
        headers={
            "Origin": "http://localhost:5173",
            "Access-Control-Request-Method": "POST",
        },
    )
    assert response.status_code == 200
    assert response.headers["access-control-allow-origin"] == "http://localhost:5173"
```

这次应该得到 **4 passed**。这个测试证明 CORS 中间件允许了该源发起 `POST /projects` 的预检；它不证明认证或权限正确，后者由另外的用例覆盖。

### 8.3 从 OpenAPI 生成 TypeScript 类型

保持后端运行，在前端项目根目录执行：

```powershell
npm install -D openapi-typescript
npx openapi-typescript http://127.0.0.1:8000/openapi.json -o src/api/schema.d.ts
```

以后每次后端模型变更，重新执行生成命令即可。也可以在 `package.json` 加一个脚本：

```json
{
  "scripts": {
    "gen:api": "openapi-typescript http://127.0.0.1:8000/openapi.json -o src/api/schema.d.ts"
  }
}
```

`openapi-typescript` 目前处于维护模式，仍可用于生成类型；如果你在评估新项目，也可以同时了解 `openapi-ts`、Orval 等方案。本篇继续使用它，是因为一条命令就能得到本教程需要的纯类型，不绑定前端框架。

生成文件里会有 `components["schemas"]`，按 Pydantic 类名包含 `UserRead`、`ProjectRead`、`TaskRead`、`TaskCreate`、`TaskUpdate`、`TaskPage` 等类型。这样字段改名或增减时，前端在编译期就能发现不一致，而不是等运行时 `undefined`。

在前端的 `.env.local` 里配置 API 地址（直连模式）：

```dotenv
VITE_API_BASE=http://127.0.0.1:8000
```

修改 Vite 环境变量后要重启前端开发服务器。

如果 TypeScript 提示不认识 `import.meta.env`，检查 `src/vite-env.d.ts` 是否存在并包含 `/// <reference types="vite/client" />`（用 Vite 模板创建的项目通常自带这个文件）。

### 8.4 一个可复用的 `fetch` 封装

新建 `src/api/client.ts`。下面的代码只使用生成的类型和浏览器标准 API，不绑定 React 或 Vue：

```ts
import type { components } from "./schema";

export type Token = components["schemas"]["Token"];
export type TaskRead = components["schemas"]["TaskRead"];
export type TaskCreate = components["schemas"]["TaskCreate"];
export type TaskUpdate = components["schemas"]["TaskUpdate"];
export type TaskPage = components["schemas"]["TaskPage"];

type ErrorBody = { detail?: unknown };

const API_BASE: string = import.meta.env.VITE_API_BASE ?? "";
const TOKEN_KEY = "taskflow_token";
let accessToken: string | null = localStorage.getItem(TOKEN_KEY);

export function setAccessToken(token: string | null): void {
  accessToken = token;
  if (token) localStorage.setItem(TOKEN_KEY, token);
  else localStorage.removeItem(TOKEN_KEY);
}

export class ApiError extends Error {
  constructor(
    public readonly status: number,
    public readonly detail: unknown,
  ) {
    super(typeof detail === "string" ? detail : "请求失败");
    this.name = "ApiError";
  }
}

async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  const headers = new Headers(init.headers);
  const isFormBody =
    init.body instanceof FormData || init.body instanceof URLSearchParams;
  if (init.body && !isFormBody && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  if (accessToken) {
    headers.set("Authorization", `Bearer ${accessToken}`);
  }

  const response = await fetch(`${API_BASE}${path}`, { ...init, headers });
  if (!response.ok) {
    const body = (await response.json().catch(() => ({}))) as ErrorBody;
    if (response.status === 401) setAccessToken(null);
    throw new ApiError(response.status, body.detail ?? `HTTP ${response.status}`);
  }
  if (response.status === 204) return undefined as T;
  return (await response.json()) as T;
}

export async function login(email: string, password: string): Promise<void> {
  // 后端使用 OAuth2 密码表单：字段名是 username / password，内容类型由 URLSearchParams 自动设置。
  const token = await request<Token>("/auth/login", {
    method: "POST",
    body: new URLSearchParams({ username: email, password }),
  });
  setAccessToken(token.access_token);
}

export function createTask(projectId: number, payload: TaskCreate): Promise<TaskRead> {
  return request<TaskRead>(`/projects/${projectId}/tasks`, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function updateTask(taskId: number, payload: TaskUpdate): Promise<TaskRead> {
  return request<TaskRead>(`/tasks/${taskId}`, {
    method: "PATCH",
    body: JSON.stringify(payload),
  });
}

export type TaskFilters = {
  status?: "todo" | "doing" | "done";
  priority?: "low" | "medium" | "high";
  q?: string;
  page?: number;
  pageSize?: number;
};

export function listTasks(
  projectId: number,
  filters: TaskFilters = {},
): Promise<TaskPage> {
  const params = new URLSearchParams();
  if (filters.status) params.set("status", filters.status);
  if (filters.priority) params.set("priority", filters.priority);
  if (filters.q?.trim()) params.set("q", filters.q.trim());
  if (filters.page) params.set("page", String(filters.page));
  if (filters.pageSize) params.set("page_size", String(filters.pageSize));
  const query = params.toString();
  return request<TaskPage>(
    `/projects/${projectId}/tasks${query ? `?${query}` : ""}`,
  );
}
```

调用示例（放进任意组件或 store 的动作函数中都可以）：

```ts
import { ApiError, login, createTask, listTasks, updateTask } from "../api/client";

try {
  await login("alice@example.com", "correct-horse-battery");
  const page = await listTasks(1, { status: "todo", priority: "high", q: "筛选" });
  const task = await createTask(1, { title: "接通看板", priority: "high" });
  const done = await updateTask(task.id, { status: "done" });
  console.log(page.total, done.status);
} catch (error) {
  if (error instanceof ApiError) {
    if (error.status === 422 && Array.isArray(error.detail)) {
      // Pydantic 校验详情：[{ loc: ["body", "title"], msg: "...", type: "..." }]
      console.table(error.detail);
    } else {
      // 401 已清除本地 token，可在这里跳转登录页；403/404/409 给出对应提示。
      console.error(error.status, error.detail);
    }
  }
}
```

这段封装处理了几个前端接入时最常踩的问题：

- `login` 必须用 `URLSearchParams`，不要 `JSON.stringify`；否则后端 OAuth2 表单解析不到 `username`，会返回 422。
- 请求体是普通对象时才加 `Content-Type: application/json`；FormData 或 URLSearchParams 交给浏览器自己设置边界或编码。
- 204 没有响应体，不能调用 `response.json()`；所以要特判状态码。
- 401 清除 token 并抛出 `ApiError`，交给路由守卫或拦截器跳转；403、409 等保留状态码，UI 才能给出准确提示。
- `TaskCreate`、`TaskUpdate` 从后端契约生成，新增字段时前后端一起更新。
- 局部字符串类型 `"todo" | "doing" | "done"` 和 Pydantic 枚举保持一致；也可以从生成类型中提取联合类型。

**安全提醒**：为了学习方便，这里把 token 放在 `localStorage`。只要站点有 XSS，脚本就能读到它。正式项目请评估用 `HttpOnly; Secure; SameSite` Cookie 保存会话，并同时处理 CSRF、刷新令牌和退出登录；不要把“能登录”当成“认证做完”。

### 8.5 连通性排查顺序

出现浏览器请求失败时按这个顺序查，而不是乱改 CORS：

1. 浏览器 Network 面板：请求 URL 是否正确？方法、Content-Type、请求体是否和 Swagger 里一样？
2. 有没有 `OPTIONS` 预检？它的响应状态和 `Access-Control-Allow-Origin` 是不是当前页面的源（包含协议、主机、端口）？
3. `.env` 的 `CORS_ORIGINS` 与浏览器地址栏的 `origin` 完全一致吗？改完 `.env` 后后端重启了吗？
4. 请求返回 422 时，展开响应的 `detail[].loc`，确认是字段名、字段类型还是缺少必填项。
5. 一直 401：先确认 token 没过期，再确认 `Authorization` 头是 `Bearer <token>`（一个空格），不是把 token 放进请求体；Swagger Authorize 和前端 `localStorage` 是两套独立状态，互不影响。
6. 前端 `VITE_API_BASE` 改了但没生效：重启 Vite；浏览器请强刷一次。

### 8.6 本章验收

- [ ] `/docs` 里不再有重复的 `/health`，所有业务接口齐全。
- [ ] `uv run pytest -q` 为 4 passed（包括新加的 CORS 预检测试）。
- [ ] `npx openapi-typescript` 能生成 `src/api/schema.d.ts`，其中有 `TaskRead` 等类型。
- [ ] 前端可以：登录并保存 token → 获取项目 → 创建任务 → 按筛选条件列出任务 → 把任务通过 PATCH 从 `todo` 改为 `done`。
- [ ] 退出登录后清除 token 和当前用户状态；手动把 token 改坏后请求会收到 401 并跳回登录页。
- [ ] 你能解释 CORS 预检与 401/403 鉴权的区别。

**加餐练习**：在前端做一个登录页和任务看板页，看板分 `todo / doing / done` 三列；拖动后调用 `PATCH /tasks/{id}` 只传 `{ "status": "doing" }`，失败时把卡片恢复原位并显示 `ApiError.detail`。

<a id="ch9"></a>

## 第 9 章 进阶与部署：离上线还差哪些步骤

**本章目标**：知道当前同步栈何时该迁移到异步、怎样切回 MySQL、如何把应用装进容器，并用清单核对生产环境风险。预计 4～6 小时。本章的 Dockerfile 和异步示例是选做与参考，不需要一次性全部落地。

### 9.1 同步还是异步：不要只改一个关键字

当前项目的数据访问栈是：

```text
def 接口函数
  → FastAPI 把它放进线程池
  → 同步 SQLAlchemy Session
  → PyMySQL（同步驱动）
  → MySQL
```

这是完整的同步链路，简单、可预测、易调试。FastAPI 会把普通 `def` 接口放到线程池，因此一个请求在等数据库时，事件循环仍能处理其他请求。对本项目的规模，这已经足够。

如果换成：

```python
@app.get("/tasks")
async def list_tasks(db: DBSession):
    rows = db.scalars(select(Task)).all()  # 仍然是同步阻塞调用
```

这个函数直接运行在事件循环线程里，同步数据库调用会把整个事件循环卡住，其他请求只能等待。**只加 `async` 不会自动提升性能，反而可能更糟。**

什么时候值得整套迁移到异步？

- 接口需要同时调用多个外部 HTTP / 对象存储 / 消息服务，且这些客户端提供异步 API。
- 使用 WebSocket、SSE 等长连接和大量并发 I/O。
- 压测证明瓶颈在 I/O 等待，而不是数据库写入锁、CPU 或外部服务本身。

异步版的数据层会是这样的（**这是独立示例，不与当前同步 `engine` 混用**）：

```python
from collections.abc import AsyncIterator
from typing import Annotated

from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

# 需要安装异步驱动，例如 asyncmy（MySQL）或 asyncpg（PostgreSQL）
async_engine = create_async_engine("mysql+asyncmy://user:password@127.0.0.1:3306/fastapiproject")
AsyncSessionLocal = async_sessionmaker(async_engine, expire_on_commit=False)


async def get_async_db() -> AsyncIterator[AsyncSession]:
    async with AsyncSessionLocal() as session:
        yield session


@router.get("/async-version/tasks")
async def list_tasks_async(
    db: Annotated[AsyncSession, Depends(get_async_db)],
):
    result = await db.scalars(select(Task))
    return list(result)
```

真正迁移时需要同步完成：

1. 安装适配数据库的异步驱动，替换依赖。
2. 把 `create_engine` / `Session` 换成 `create_async_engine` / `AsyncSession`，所有查询、`commit`、`refresh` 都加 `await`。
3. 把所有涉及的依赖、Service、Controller 改为异步，不要一半同步一半异步混用 Session。
4. 迁移入口单独处理：现有 `migrator.py` 使用同步 engine，需要保留同步驱动连接配置，或改用正确的异步 Alembic 模板。**不要直接把异步 URL 塞给当前同步迁移工具。**
5. 重新跑完整测试和压测；确认没有在 `async def` 里调用 `requests`、同步文件 I/O 或同步数据库。

对于 CPU 密集或耗时任务（生成报表、图片处理、发送大量邮件），不要塞进请求线程里“硬扛”。用后台任务队列（如 Redis + RQ / Celery / Arq）和独立 worker；FastAPI 的 `BackgroundTasks` 只适合响应后立即完成的轻量任务，不负责持久化、重试和跨进程调度。

### 9.2 从 SQLite 切换到 MySQL

现有项目的默认配置本来就是 MySQL：`DB_CONNECTION=mysql+pymysql`、`DB_HOST=127.0.0.1`、`DB_PORT=3306`。学习阶段只是用 `DATABASE_URL` 覆盖了它。

**准备数据库**：可以安装 MySQL 8.x，也可以用 Docker 起一个开发实例（需要本机 Docker 正在运行）：

```powershell
docker run --name taskflow-mysql --env MYSQL_ROOT_PASSWORD=dev-only-password --env MYSQL_DATABASE=fastapiproject --publish 3306:3306 --detach mysql:8.4
```

如果你用本地 MySQL，在管理工具中执行：

```sql
CREATE DATABASE fastapiproject CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

**修改 `.env`**：

1. **注释或删除** `DATABASE_URL=sqlite:///./dev.db`。它优先级高于 `DB_*`，如果不移除，你仍会连 SQLite，然后困惑为什么 MySQL 里没有表。
2. 填写真实的数据库配置（密码不要提交）：

```dotenv
DB_CONNECTION=mysql+pymysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=fastapiproject
DB_USERNAME=root
DB_PASSWORD=dev-only-password
```

**执行迁移和验证**：

```powershell
uv run --env-file .env python -m app.database.migrator migrate
uv run --env-file .env python -m app.database.migrator status
uv run uvicorn app.routes:app --reload --env-file .env
```

然后在 Swagger 重新走一遍注册、创建项目、添加成员、创建任务、回滚成员等关键流程。测试配置里的 `conftest.py` 会强制使用自己的 SQLite 文件，所以 `uv run pytest -q` 不会碰 MySQL；这也意味着**自动化测试通过不代表已经在 MySQL 上验证过**，至少手动或另建集成测试验证一次关键路径。

注意：

- SQLite 的 `dev.db` 数据不会自动搬到 MySQL。数据库迁移工具迁移的是**表结构**，不是业务数据；如果需要保留学习数据，写一次性导入脚本，顺便练习 `SELECT` 和 `INSERT`。
- MySQL 中两个外键约束、索引名长度、大小写排序规则和 SQLite 可能不同。本项目的迁移只用了两边都支持的基本操作，但仍要在真实 MySQL 上跑一遍。
- 上线后数据库账号使用最小权限，不要用 root；备份、监控、连接数上限要配置。

### 9.3 容器化参考配置

项目根目录新建 `Dockerfile`（Linux 容器）：

```dockerfile
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /srv/app

RUN pip install --no-cache-dir uv

COPY pyproject.toml uv.lock README.md ./
RUN uv sync --frozen --no-dev --no-install-project

COPY app ./app

EXPOSE 8000
CMD ["uv", "run", "--no-sync", "uvicorn", "app.routes:app", "--host", "0.0.0.0", "--port", "8000"]
```

同目录新建 `.dockerignore`：

```text
.git
.venv
.env
*.db
*.db-*
.test-data
.pytest_cache
.ruff_cache
__pycache__
*.pyc
```

构建和运行：

```powershell
docker build -t taskflow-api .
docker run --rm --env-file .env -p 8000:8000 taskflow-api
```

说明：

- 构建时 `uv sync --frozen --no-dev` 按 `uv.lock` 安装运行依赖，**不会把测试依赖装进运行镜像**；换了依赖后记得先在本机执行 `uv add` / `uv add --dev` 更新 lock 文件并提交。
- `.env` 不 COPY 进镜像，运行时用 `--env-file` 或平台的 Secret 注入。`--env-file` 只是给容器进程传环境变量，并不是把文件复制进镜像。
- 容器里的 `127.0.0.1` 指容器自己。若 MySQL 在宿主机上，`.env` 的 `DB_HOST` 需要让容器能访问宿主机（Docker Desktop 常用 `host.docker.internal`）；生产环境应连接独立数据库服务或容器网络中的服务名。
- 镜像启动前先执行迁移（把迁移作为单独的发布步骤跑一次，而不是每个副本各自启动时都跑）：

```powershell
docker run --rm --env-file .env taskflow-api uv run --no-sync python -m app.database.migrator migrate
```

- 迁移应尽量向后兼容：先加列 / 新表，部署新代码，再清理旧列，避免滚动发布期间旧实例报错。破坏性迁移前先备份，确认回滚方案。
- 生产环境不要使用 `--reload`。需要多进程时，由平台 / 容器编排或 Uvicorn workers 启动；先确保数据库使用 MySQL 等适合多实例的数据库，而不是多个进程共享 SQLite 文件。

### 9.4 上线前清单

| 检查项   | 要求                                                     |
| ----- | ------------------------------------------------------ |
| 密钥    | `.env` 不提交；`SECRET_KEY` 为随机长值；怀疑泄露立即轮换                 |
| 调试    | `DEBUG=false`；不要在公网暴露 traceback 或 SQL 日志               |
| CORS  | 只允许真实前端源；不使用 `*` 搭配凭证；核对协议、域名、端口                       |
| HTTPS | 通过反向代理或平台终止 TLS，前端只请求 HTTPS；不通过明文 HTTP 传 token         |
| 认证    | 理解短 token 的退出 / 撤销限制；上线前考虑刷新令牌、登录限流、邮箱验证、密码找回          |
| 数据库   | 不用 root；限制网络访问；备份与恢复演练；迁移先在测试环境演练                      |
| 文档    | 对外 `/docs` 是否开放取决于产品；敏感内部接口可关闭或加访问控制                   |
| 健康检查  | `/health` 只证明进程能响应；重要服务可增加数据库连通性 readiness 检查          |
| 日志    | 不打印密码、token、完整 Cookie；使用集中式日志并设置保留策略                   |
| 依赖    | 定期更新 fastapi、pydantic、sqlalchemy、pyjwt、pwdlib 等；关注安全公告 |
| 测试    | 每次发布前跑 `pytest`；增加前端联调与 MySQL 关键路径测试                   |

“部署成功”不是终点。先把本项目的 Docker 镜像或任意云平台跑通，再配置一个真实域名和 HTTPS，观察访问日志；这比继续加功能更能让你理解全栈。

### 9.5 学完本项目后的进阶路线

按优先级挑，不要同时开五个坑：

1. **认证完整化**：刷新令牌、退出黑名单 / 会话表、邮箱验证、密码重置、登录限流。每加一项都写测试。
2. **产品功能**：任务评论、标签、附件上传（校验大小 / 类型，文件存对象存储而非数据库）、活动记录、项目统计接口。
3. **实时与异步**：WebSocket 或 SSE 推送看板更新；发邮件、导出报表放入后台任务队列。
4. **性能与可观测性**：索引与慢查询、连接池、Redis 缓存、结构化日志、指标、链路追踪；先测量再优化。
5. **交付能力**：CI（GitHub Actions 自动跑 ruff + pytest）、CD、数据库备份恢复演练、前端 E2E 测试。
6. **更高阶的 FastAPI**：自定义 exception handler、依赖覆盖做集成测试、Testcontainers 启动真实 MySQL、OpenAPI 客户端生成、结构化配置（pydantic-settings）、`lifespan` 管理启动 / 关闭资源。

### 9.6 本章验收

- [ ] 能说出为什么当前项目的接口用 `def`，以及改为异步需要同时改哪些层。
- [ ] 完成一次 SQLite → MySQL 的切换并重新走通关键流程；或写出你环境里无法切换的具体原因和排查记录。
- [ ] 能解释 `DATABASE_URL` 为什么必须先从 `.env` 移除。
- [ ] 能解释容器里的 `127.0.0.1` 为什么不能直接指向宿主机 MySQL。
- [ ] 对照上线清单，为当前项目逐项标注“已完成 / 未完成 / 不适用”。

<a id="ch10"></a>

## 第 10 章 毕业验收与下一步

### 10.1 最终的工程结构

完成全部必做章节后，项目应接近下面的结构（`practice_controller.py` 可以删除；`docs/` 里的本教程可以保留）：

```text
fastapiProject/
├─ app/
│  ├─ config/
│  │  ├─ app.py
│  │  ├─ database.py
│  │  ├─ security.py
│  │  └─ sqlalchemy_connection.py
│  ├─ controller/
│  │  ├─ auth_controller.py
│  │  ├─ health_controller.py
│  │  ├─ home_controller.py
│  │  ├─ project_controller.py
│  │  ├─ task_controller.py
│  │  └─ user_controller.py
│  ├─ core/
│  │  ├─ __init__.py
│  │  └─ security.py
│  ├─ database/
│  │  ├─ 20261222102130_create_users_table.py
│  │  ├─ 20261222103000_add_user_profile_fields.py
│  │  ├─ 20261222110000_create_projects_and_tasks.py
│  │  ├─ migrator.py
│  │  └─ schema.py
│  ├─ model/
│  │  ├─ __init__.py
│  │  ├─ base.py
│  │  ├─ project.py
│  │  ├─ task.py
│  │  └─ user.py
│  ├─ schema/
│  │  ├─ __init__.py
│  │  ├─ auth.py
│  │  ├─ enums.py
│  │  ├─ project.py
│  │  └─ task.py
│  ├─ service/
│  │  ├─ __init__.py
│  │  ├─ project_service.py
│  │  └─ task_service.py
│  ├─ dependencies.py
│  └─ routes.py
├─ tests/
│  ├─ conftest.py
│  └─ test_api.py
├─ docs/
│  └─ fastapi-from-zero-to-fullstack.md
├─ .env                 # 不提交
├─ .env.example
├─ .gitignore
├─ pyproject.toml
├─ uv.lock
└─ Dockerfile            # 选做
```

### 10.2 交付验收清单

- [ ] `uv sync` 能按 lock 文件恢复依赖；没有手动改 `.venv` 来“修好”环境。
- [ ] `uv run --env-file .env python -m app.database.migrator status` 显示三个迁移已应用。
- [ ] 从空的 `dev.db` 开始，`migrate` 一次可以通过；在可丢弃的库上验证过 `rollback` 再 `migrate`。
- [ ] `uv run pytest -q` 全部通过，包括 CORS 预检测试。
- [ ] Swagger 能完成：注册两个用户 → 登录 → 创建项目 → 加成员 → 建任务 → 筛选分页 → 越权 403 → 非成员 404 → 移除成员 → 删除任务和项目。
- [ ] 前端能登录，并完成至少创建、查询、修改状态三个真实请求。
- [ ] `openapi-typescript` 生成的类型可以在前端通过类型检查；字段不匹配时编译期报错。
- [ ] 仓库中没有 `.env`、`dev.db`、`.test-data/`、token 或真实密码。
- [ ] 能用 3 分钟向别人讲清“一次受保护请求如何从 token 变成当前用户，再完成权限判断”。
- [ ] 能在不看书的情况下回答下面大部分自测题。

### 10.3 作品集 README 模板

把根目录 `README.md` 扩充成别人能运行的项目说明，模板如下：

```markdown
# TaskFlow API

一个用于小团队协作的任务看板后端，也是我从前端走向全栈的实战项目。

## 技术栈
FastAPI · Pydantic v2 · SQLAlchemy 2 · JWT · SQLite（开发）/ MySQL · pytest

## 已实现
- 邮箱注册、Argon2 登录、Bearer JWT 鉴权
- 项目与成员管理、所有者 / 成员权限
- 任务 CRUD、负责人、优先级、截止日、筛选与分页
- 自动化测试、OpenAPI 契约、CORS、Docker 参考配置

## 快速开始
（写清 uv sync、.env 配置、migrate、启动命令、/docs 地址）

## 测试
uv run pytest -q

## 设计说明
（用三五句话说明分层、JWT 选择、SQLite 与 MySQL 的取舍、下一步）
```

把截图或演示链接放在 README 顶部，比只贴一堆代码更能让面试官快速理解你做了什么。

### 10.4 15 道自测题

先合上教程口述，再对照答案。能讲清 12 题以上，说明你已经开始具备全栈后端的基本判断力。

1. **FastAPI、Starlette、Uvicorn、Pydantic 各自负责什么？**\
   FastAPI 做路由、参数绑定、依赖注入、OpenAPI；Starlette 是底层 ASGI 工具集和 TestClient 的来源；Uvicorn 是运行 ASGI 应用的服务器；Pydantic 负责数据校验、转换和序列化。
2. **为什么同一个“任务”要同时有 ORM 模型和 Pydantic 模型？**\
   ORM 模型描述数据库表、关系和 Session 行为；Pydantic 模型描述 HTTP 输入输出契约。分开后数据库结构变化不会直接泄露成 API 变化，响应也能过滤哈希密码等内部字段。
3. **本项目为什么接口写 `def`？如果改成 `async def` 要注意什么？**\
   数据访问是同步 SQLAlchemy + PyMySQL，`def` 会被 FastAPI 放进线程池，不阻塞事件循环。改成 `async def` 则整个 I/O 链都应换成异步驱动和 `AsyncSession`，并 `await` 每次数据库调用。
4. **`Depends(get_db)` 的 `yield` 前后何时执行？为什么不是全局共享一个 Session？**\
   请求需要会话时进入 `yield` 前创建 Session 并注入，响应完成后执行 `yield` 后的清理并关闭。每个请求独立会话，避免事务、身份和未提交状态跨请求串扰；Session 不是线程安全的。
5. **PATCH 中 `exclude_unset=True` 和 `model_fields_set` 解决了什么问题？**\
   `exclude_unset=True` 只取客户端明确提交的字段，避免把没传的字段覆盖成默认值；`model_fields_set` 用来区分没传与显式传 `null`，从而允许清空 `description`、`due_date`，却拒绝对必填的 `title`、`name`、`status` 置空。
6. **401 和 403 有什么区别？为什么非项目成员访问项目返回 404？**\
   401 是未认证或凭证无效；403 是已认证但权限不足。为避免向无关用户泄露“这个项目 / 任务 ID 是否存在”，本项目对非成员直接返回 404，对内再对权限不足的成员返回 403。
7. **422、400、409 在本项目各举一个例子。**\
   422：标题全是空格或密码少于 8 位，请求形状不合法；400：给任务指派非项目成员、移除所有者；409：重复邮箱注册、重复添加项目成员。
8. **为什么不能明文或只用 SHA-256 存密码？Argon2 的盐有什么用？**\
   数据库泄露时明文会直接暴露密码；SHA-256 太快且无盐，容易被字典和彩虹表攻击。Argon2 是慢哈希且每个密码加随机盐，同一密码两次哈希结果不同，显著增加离线破解成本。
9. **JWT 里面有什么？能被客户端解码吗？退出登录为什么不能只靠删前端 token？**\
   本项目包含 `sub` 和 `exp`。载荷只是 Base64URL 编码，不是加密，客户端能读；签名保护完整性。服务端不保存 JWT 状态，删本地 token 只影响当前浏览器，被复制或窃取的 token 在过期前仍可能有效。因此需要短有效期，并在需要强撤销时加服务端会话 / 拒绝列表、刷新令牌轮换等。
10. **邮箱已经查过不存在了，为什么还要捕获 `IntegrityError`？**\
    两个并发注册可能同时通过查询，只有数据库唯一索引能原子地保证只能成功一个；捕获后回滚事务并返回 409。其他并发写（如重复加成员）同理。
11. **分页的 `total`、`page`、`page_size` 如何配合？为什么排序要加 `id DESC`？**\
    `total` 是满足筛选条件的总数，前端据此计算总页数；`page` 和 `page_size` 决定 `offset=(page-1)*page_size` 与 `limit`。只按秒级时间排序时同一时间创建的任务顺序不稳定，加唯一的 `id` 作为次级排序键可避免翻页重复或遗漏。
12. **迁移文件为什么不能直接 import 当前 ORM 模型？为什么不用 `Base.metadata.create_all()` 代替？**\
    迁移是数据库结构的历史记录，要固定当时的变化，模型随后还会变；import 当前模型会让旧迁移失去可重放性。`create_all()` 只会创建缺失的表，不会给已有表加列、改约束或保留升级历史，不能代替迁移。
13. **移除项目成员时，Service 做对了哪两件事？**\
    先确认调用者是所有者、目标不是所有者，并把该成员在本项目负责任务的 `assignee_id` 置空；然后删除成员关系并提交事务。这样不会留下已失去项目访问权的人仍负责项目任务的脏数据。
14. **CORS 预检什么时候触发？为什么 Swagger 或 PowerShell 调得通，浏览器仍可能调不通？**\
    跨源的 `Authorization` 头、`application/json` 等会触发浏览器先发 `OPTIONS` 预检；服务端必须允许当前源、方法和头。CORS 是浏览器同源策略的一部分，非浏览器客户端不执行该策略，所以 CLI 正常不等于浏览器可读取响应。CORS 不是登录鉴权。
15. **本项目如何防止 SQL 注入？`q` 的搜索处理还留下什么边界问题？**\
    查询条件都用 SQLAlchemy 的表达式和参数绑定，例如 `Task.title.ilike(pattern)`，没有把用户输入拼进 SQL 文本。边界是 `ilike` 把 `%`、`_` 当通配符，用户输入这些字符会扩大匹配范围；要按字面匹配需要转义并指定 `escape`。它不构成注入，但属于搜索语义细节。

### 10.5 接下来做什么

选一个方向做完并写出复盘，而不是继续收藏新教程：

- **补一个真实前端**：用 React / Vue 把第 8 章的 `client.ts` 接成看板；把加载中、空状态、401 跳转、422 字段错误、删除确认都做出来。
- **把测试做深**：覆盖 token 过期、重复并发、MySQL 集成测试；把 `pytest` 加进 CI，每次 push 自动跑。
- **部署上线**：用 Docker + 托管 MySQL 部署，配置 HTTPS 和日志，写出“故障时如何回滚迁移”的文档。
- **重构练习**：把 Service 中的 `HTTPException` 换成领域异常 + 全局异常处理器，并保持测试断言不变；体会为什么接口层与业务层解耦。

到这一步，你已经不是“只会写页面”的前端了：你亲手完成了数据建模、接口契约、认证、授权、事务、测试、契约生成和部署准备。继续做全栈项目时，反复使用这套流程：**先定契约和数据，再写最少可工作的路径，用测试守住规则，最后优化与部署。**

<a id="appendix-a"></a>

## 附录 A 命令速查

以下都在项目根目录执行：

```powershell
# 环境与启动
uv sync
uv run uvicorn app.routes:app --reload --env-file .env
uv run uvicorn app.routes:app --reload --port 8001 --env-file .env

# 添加依赖
uv add "pwdlib[argon2]" pyjwt python-multipart email-validator
uv add --dev pytest httpx2

# 数据库迁移：学习用 SQLite，配置写在 .env
uv run --env-file .env python -m app.database.migrator migrate
uv run --env-file .env python -m app.database.migrator status
uv run --env-file .env python -m app.database.migrator rollback

# 查看表名
uv run --env-file .env python -c "from sqlalchemy import inspect; from app.config.sqlalchemy_connection import engine; print(inspect(engine).get_table_names())"

# 导入自检与测试
uv run --env-file .env python -c "from app.routes import app; print(len(app.routes), 'routes')"
uv run pytest -q

# 生成前端类型（在后端运行、前端项目根目录执行）
npm install -D openapi-typescript
npx openapi-typescript http://127.0.0.1:8000/openapi.json -o src/api/schema.d.ts

# 可选：容器
docker build -t taskflow-api .
docker run --rm --env-file .env -p 8000:8000 taskflow-api
docker run --rm --env-file .env taskflow-api uv run --no-sync python -m app.database.migrator migrate
```

<a id="appendix-b"></a>

## 附录 B 常见报错排查

| 现象                                           | 先检查什么                                              | 处理                                                              |
| -------------------------------------------- | -------------------------------------------------- | --------------------------------------------------------------- |
| `ModuleNotFoundError: No module named 'app'` | 当前目录是不是项目根？有没有用 `uv run`？                          | `cd` 到项目根，统一用 `uv run ...`                                      |
| `Could not import module "app.routes"`       | `app/routes.py` 是否存在，启动参数冒号前后是否写对                  | 从项目根执行 `uv run uvicorn app.routes:app --reload --env-file .env` |
| 启动报 `缺少 SECRET_KEY`                          | 启动命令是否带 `--env-file .env`，`.env` 是否写了 `SECRET_KEY` | 补上环境文件参数和密钥，重启终端                                                |
| `/auth/login` 返回 422，`loc` 指向 `username`     | 是否传了 JSON？是否字段名写成 `email`？                         | 发 `application/x-www-form-urlencoded`，字段名 `username`、`password` |
| `no such table: users`                       | `.env` 指向哪个数据库？迁移执行了吗？                             | 先看 `migrator status`，用同一 `.env` 执行 `migrate`                    |
| `unable to open database file`               | 启动目录不同，导致 `sqlite:///./dev.db` 指到别处；目录不存在或没有写权限    | 统一从项目根启动，检查 `DATABASE_URL` 路径和目录权限                              |
| `Can't connect to MySQL server ... (10061)`  | MySQL 服务是否启动，`DB_HOST/DB_PORT` 是否正确                | 先启动 MySQL 或用 Docker 实例；容器内访问宿主机用容器可解析的地址                        |
| `database is locked`（SQLite）                 | 是否有多个写进程 / 未结束事务 / 文件被其他程序占用                       | 开发时关掉多余实例；生产多写场景切 MySQL；检查是否有长时间未提交的事务                          |
| `PendingRollbackError` 或 Session 处于失败状态      | 某次 `flush/commit` 失败后是否没有 `rollback()`             | 在异常处理分支先回滚再返回错误或继续查询                                            |
| 自己构造 Pydantic 模型时报 `ValidationError`         | 字段类型、长度约束、`extra="forbid"` 是否满足                    | 看错误里的 `loc` 和 `msg`；接口场景直接返回 422 即可                             |
| 浏览器报 CORS 错误，但终端请求正常                         | `OPTIONS` 响应头、页面 origin、`.env` 白名单、改完是否重启          | 对照第 8.2、8.5 节逐步排查                                               |
| 请求出现 307 重定向到带尾斜杠的地址                         | 前端路径和路由声明是否差了一个 `/`                                | 路由用 `@router.get("")` 且前端请求 `/projects`；代理 rewrite 不要多写尾斜杠      |
| 测试修改了开发数据                                    | 测试是否在导入 `app.*` 之后才设置 `DATABASE_URL`               | 保持 `conftest.py` 顶部先设置环境变量再导入；不要在测试里导入 `.env` 指向的 engine        |

<a id="appendix-c"></a>

## 附录 C 官方学习资源

下面按“与本教程配合阅读”的顺序列出，遇到细节争议优先看官方文档：

- [FastAPI 官方教程](https://fastapi.tiangolo.com/tutorial/)：路径参数、查询参数、请求体、响应模型、依赖注入等主题的权威示例。
- [FastAPI：并发与 async / await](https://fastapi.tiangolo.com/async/)：为什么同步依赖要用 `def`。
- [FastAPI：OAuth2 密码模式 + JWT](https://fastapi.tiangolo.com/tutorial/security/oauth2-jwt/)：`pwdlib`、`PyJWT` 的官方用法。
- [FastAPI：更大的应用](https://fastapi.tiangolo.com/tutorial/bigger-applications/)：`APIRouter` 与项目拆分。
- [FastAPI：测试](https://fastapi.tiangolo.com/tutorial/testing/) 和 [依赖覆盖测试](https://fastapi.tiangolo.com/advanced/testing-dependencies/)：TestClient、fixture 与替换依赖。
- [FastAPI：CORS](https://fastapi.tiangolo.com/tutorial/cors/) 和 [FastAPI：容器部署](https://fastapi.tiangolo.com/deployment/docker/)。
- [Pydantic 文档](https://docs.pydantic.dev/latest/)：`BaseModel`、`Field`、validator、`ConfigDict`、序列化。
- [SQLAlchemy 2.0 Unified Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)：Engine、Session、ORM 查询与关系。
- [PyJWT 文档](https://pyjwt.readthedocs.io/en/stable/) 与 [pwdlib 文档](https://frankie567.github.io/pwdlib/)。
- [MDN：跨源资源共享 CORS](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Guides/CORS) 与 [HTTP 响应状态码](https://developer.mozilla.org/zh-CN/docs/Web/HTTP/Reference/Status)。
- [openapi-typescript](https://openapi-ts.dev/)：从 OpenAPI 生成 TypeScript 类型。

***

> **最后一句**：教程的价值不在于读完，而在于你能否在空目录、没有提示的情况下，重新写出注册登录和一条带权限的任务查询，并用测试证明它是对的。卡住时回到报错、最小复现和官方文档，这三样比任何“终极教程”都可靠。祝你顺利完成第一个全栈项目。
