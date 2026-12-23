# 用户管理系统

一个基于 FastAPI 的信息采集 + 用户管理 + 待办事项管理系统，支持新闻信息采集入库、用户注册/登录、待办事项增删改查。

## 技术栈

- Python 3.14 + FastAPI（接口）
- Pydantic v2（数据校验）
- APIRouter（路由分层）
- MySQL（数据库）
- SQLAlchemy（数据模型）
- pytest（测试框架）
- Postman / Apifox（接口测试）
- requests（访问浏览器）
- BeautifulSoup（html解析）

## 快速开始

### 1. 克隆仓库
```bash
git clone https://github.com/WangChuanRiverGhost/ywq_project.git
cd 项目/用户管理项目
```

### 2. 安装依赖
```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```
1、在项目\用户管理项目目录下新建：  
.env文件  
2、复制.env.example中的文本到.env中，并填充字段内容：  
mysql+pymysql://你的账号:你的密码@localhost:3306/你的库名?charset=utf8mb4  
3、运行create_tables.py，创建表

### 3. 启动项目
```bash
uvicorn main:app --reload
```

### 4. 打开接口文档
浏览器访问 http://127.0.0.1:8000/docs 就能看到 Swagger 文档，所有接口都能在线测试。

## 项目结构

```
用户管理项目/
├── main.py                     # 应用入口
├── routers/                    # 路由层（按模块分文件）
│   ├── users.py                # 用户模块
│   ├── todos.py                # 待办模块
│   └── crawler.py              # 爬虫模块
├── service/                    # 服务层
│   ├── crawler_service.py      # 调用爬虫
│   └── persist_items.py        # 数据计算
├── schemas/                    # Pydantic 模型层
├── models/                     # 数据库模型
├── crud/                       # 数据库操作层
├── data/                       # 爬取的正文文件（txt文件，路径存在数据库中）
├── tests/                      # 测试文件
├── database.py                 # 数据库连接
├── requirements.txt            # 依赖清单
├── .env                        # (本地，不提交git)配置字段与信息
├── .env.example                # 配置字段
├── config.py                   # 配置数据模型
└── README.md                   # 本文件
```

## 接口清单

### 用户模块
- `POST /users/register` — 用户注册
- `POST /users/login` — 用户登录
- `GET /users/my-account` — 登录后进入指定用户主页（token）

### 待办模块
- `POST /todos/create-todo` — 新增待办
- `GET /todos/check-todo` — 查所有待办
- `GET /todos/check-todoid` — 查指定id待办
- `GET /todos/check-todo/not-finished` — 查未完成待办
- `GET /todos/check-todo/finished` — 查已完成待办
- `PUT /todos/edit-todo/{todo_id}` — 修改某一条待办状态
- `DELETE /todos/delete-todo/{todo_id}` — 删除某一条待办

### 爬虫模块
- `POST /crawler/run` — 调用爬虫
- `GET /crawler/items` — 查爬虫表（指定字段关键字查询/页数查询）
- `GET /crawler/news` — 查新闻表（指定字段关键字查询/页数查询）

## 接口测试
项目启动后，可通过 Swagger UI、Postman 或 Apifox 测试接口。推荐先用 /docs 确认接口定义，再用 Postman / Apifox 做完整流程测试。  

### 1、启动服务
```
uvicorn main:app --reload
```
启动后访问：http://127.0.0.1:8000/docs

### 2、用postman测试
#### 步骤一：注册用户
方法：POST  
url：http://127.0.0.1:8000/users/users
body：
```
{
  "username": "aaa",
  "password": "12345678",
  "email": "aaa@outlook.com"
}
```
预期响应：200 OK
用户名重复/密码长度不符合要求：400 Bad Request
#### 步骤二：登录并获取token
方法：POST  
url：http://127.0.0.1:8000/users/users/login
body：
```
{
  "username": "aaa",
  "password": "12345678"
}
```
预期响应：200 OK
用户名不存在/密码错误：401 Unauthorized
#### 步骤三：用token访问接口
方法：GET
url：http://127.0.0.1:8000/users/my-account
body：
```
{
  "user_id": 1
}
```
预期响应：200 OK
## 未来计划
加部署