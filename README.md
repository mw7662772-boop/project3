# Blog —— Django 博客实验（19-1 & 19-5）

基于 Django 5.2 的入门博客项目，完整实现「基础博客」与「带用户权限的保护博客」两阶段要求。

## 一、功能说明

### 19-1. Blog（基础博客）
- 项目名 `Blog`，应用名 `blogs`，数据模型 `BlogPost` 包含 `title`、`text`、`date_added` 三个字段。
- 创建超级用户并通过 `/admin/` 管理站点发布短文章。
- 首页 `/` 按时间倒序（最新在前，即时间顺序）展示全部文章。
- 提供新增文章表单 `/posts/new/` 与编辑文章表单 `/posts/<pk>/edit/`，并已实际填写验证。

### 19-5. Protected Blog（保护博客）
- `BlogPost.author` 外键关联 `django.contrib.auth.models.User`，每篇文章都属于特定用户；后台创建文章时自动绑定当前管理员。
- 所有文章（含作者名与发布时间）对匿名用户公开可读。
- 仅注册登录用户可新增文章；新增时 `author` 自动设为 `request.user`，无法伪造。
- 编辑视图在处理任何 GET/POST 表单数据**之前**先校验 `post.author_id == request.user.id`，非作者访问直接返回 `HTTP 403 Forbidden`；首页也仅对作者显示 Edit 链接。
- 提供 `/accounts/register/` 注册页，登录/登出使用 Django 内置认证视图。

## 二、项目结构

```
Blog/                        # 仓库根目录（含 manage.py）
├── manage.py                # Django 命令行入口
├── requirements.txt         # 依赖清单：Django==5.2.20
├── db.sqlite3               # 预置 SQLite 数据库（含超级用户与示例文章）
├── Blog/                    # 项目配置包
│   ├── settings.py          # 应用注册、模板目录、登录跳转配置
│   ├── urls.py              # 根路由：admin / accounts / blogs
│   ├── wsgi.py, asgi.py
└── blogs/                   # 业务应用
    ├── models.py            # BlogPost 模型（含 author 外键）
    ├── forms.py             # BlogPostForm（ModelForm，字段 title/text）
    ├── views.py             # home / new_post / edit_post / register
    ├── urls.py              # 应用路由
    ├── admin.py             # 后台注册、自动绑定作者
    ├── tests.py             # 7 项自动化测试（公开访问、时序、鉴权、越权拦截）
    ├── migrations/          # 0001 初始模型、0002 增加作者、0003 非空约束
    ├── management/commands/seed_demo.py  # 一键生成演示账号与文章
    └── templates/...        # 详见 templates/
templates/
├── base.html                # 公共导航与样式
├── blogs/home.html          # 首页文章列表
├── blogs/post_form.html     # 新增/编辑共用表单
└── registration/
    ├── login.html           # 登录页
    └── register.html        # 注册页
```

## 三、环境与运行

依赖：Python 3.10+（本地验证环境 Python 3.13.14）、`Django==5.2.20`（见 `requirements.txt`，标准库 SQLite，无需额外数据库服务）。

```bash
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

访问：

| 路径 | 说明 |
| --- | --- |
| `/` | 首页，公开查看全部文章（按时间倒序） |
| `/posts/new/` | 新增文章（需登录） |
| `/posts/<pk>/edit/` | 编辑自己的文章（需登录且为作者） |
| `/accounts/register/` | 注册新用户 |
| `/accounts/login/` | 登录 |
| `/admin/` | Django 管理站点 |

如需从零创建管理员：`python manage.py createsuperuser`，然后登录 `/admin/` 在 **Blogs → Blog posts** 中添加文章。

## 四、必要数据及获取方法

仓库已附带 `db.sqlite3`，克隆后直接 `python manage.py runserver` 即可看到示例文章。内置账号（仅用于课程实验演示）：

| 用户名 | 密码 | 角色 |
| --- | --- | --- |
| `admin` | `AdminPass2026!` | 超级用户，通过 admin 站点创建了 2 篇短文章 |
| `alice` | `AlicePass2026!` | 普通注册用户，拥有 1 篇文章 |
| `bob` | `BobPass2026!` | 普通注册用户，用于测试越权编辑被拦截 |

若不想使用附带数据库，可在 `migrate` 后执行 `python manage.py seed_demo` 幂等重建上述账号与 3 篇示例文章；也可删除 `db.sqlite3` 后重新 `migrate` 并手工通过 admin 与表单录入。

## 五、验证方式

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py test blogs -v 2
```

7 项测试覆盖：匿名可读且按时间倒序、匿名新增/编辑被重定向到登录页、注册流程、登录用户新增并自动绑定作者、作者编辑自己的文章、非作者 GET/POST 编辑均返回 403 且数据不变、admin 站点创建文章自动绑定超级用户。

## 六、GitHub 仓库地址

- 课程项目：**小项目三-Web开发**（19-1 Blog & 19-5 Protected Blog）
- 仓库地址：<https://github.com/mw7662772-boop/project3>（公开仓库，助教与任课教师可直接访问）

仓库已推送并保留真实渐进提交记录（`19-1` 基础实现 → `19-5` 权限保护与迁移 → 测试、演示数据与文档 → README 与报告地址更新）。克隆运行：

```bash
git clone https://github.com/mw7662772-boop/project3.git
cd project3
python -m pip install -r requirements.txt
python manage.py runserver
```
