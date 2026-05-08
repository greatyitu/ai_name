# AI 取名系统

基于 FastAPI 和 DeepSeek 大模型构建的智能姓名生成系统，可为用户提供兼具音律美感、深刻寓意与文化内涵的个性化姓名方案。

## 技术栈

- **框架**: FastAPI 0.104.1
- **数据库**: MySQL 8.0+ (使用 SQLAlchemy 2.0 和 Alembic 进行迁移)
- **大模型**: DeepSeek Chat API
- **认证**: JWT (PyJWT)
- **邮件服务**: FastAPI-Mail
- **密码加密**: Argon2 (pwdlib)

## 环境要求

- Python 3.10+
- MySQL 8.0+
- DeepSeek API Key

## 快速开始

### 1. 克隆项目

```bash
git clone <repository-url>
cd ai_name
```

### 2. 创建虚拟环境

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 配置环境变量

复制并修改 `.env` 文件：

```bash
cp .env.example .env
```

编辑 `.env` 文件，配置以下内容：

```env
# 服务配置
APP_NAME=AI取名系统
APP_HOST=127.0.0.1
APP_PORT=8000

# 数据库配置
DB_URI="mysql+aiomysql://username:password@localhost:3306/ai_name?charset=utf8mb4"

# 邮箱配置 (163邮箱示例)
MAIL_USERNAME="your-email@163.com"
MAIL_PASSWORD="your-email-password-or-app-token"
MAIL_FROM="your-email@163.com"
MAIL_PORT=465
MAIL_SERVER="smtp.163.com"
MAIL_FROM_NAME="AI取名系统"
MAIL_STARTTLS=False
MAIL_SSL_TLS=True

# JWT配置 (建议使用至少32位的随机密钥)
JWT_SECRET_KEY="your-secret-key-at-least-32-characters"
JWT_ACCESS_TOKEN_EXPIRE_DAYS=15
JWT_REFRESH_TOKEN_EXPIRE_DAYS=30

# DeepSeek API配置
DEEPSEEK_API_KEY="your-deepseek-api-key"
```

### 5. 初始化数据库

```bash
# 创建数据库表
alembic upgrade head
```

### 6. 启动服务

```bash
uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

### 7. 访问文档

启动后访问以下地址查看 API 文档：

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API 接口

### 认证接口

| 接口 | 方法 | 描述 |
|------|------|------|
| `/auth/send-code` | POST | 发送注册验证码 |
| `/auth/register` | POST | 用户注册 |
| `/auth/login` | POST | 用户登录 |
| `/auth/refresh` | POST | 刷新访问令牌 |

### 取名接口

| 接口 | 方法 | 描述 |
|------|------|------|
| `/name/` | POST | 生成姓名（需登录） |

### 接口使用示例

#### 1. 发送验证码

```bash
curl -X POST http://127.0.0.1:8000/auth/send-code \
  -H "Content-Type: application/json" \
  -d '{"email": "your-email@example.com"}'
```

#### 2. 用户注册

```bash
curl -X POST http://127.0.0.1:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "your-email@example.com",
    "username": "username",
    "password": "password",
    "confirm_password": "password",
    "code": "123456"
  }'
```

#### 3. 用户登录

```bash
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "your-email@example.com",
    "password": "password"
  }'
```

#### 4. 生成姓名

```bash
curl -X POST http://127.0.0.1:8000/name/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-access-token" \
  -d '{
    "surname": "张",
    "gender": "男",
    "length": "三字",
    "other": "儒雅风格",
    "exclude": ["张伟", "张明"]
  }'
```

## 项目结构

```
ai_name/
├── alembic/                 # 数据库迁移
│   ├── versions/            # 迁移脚本
│   └── env.py              # 迁移配置
├── core/                    # 核心模块
│   ├── agent.py            # 大模型交互逻辑
│   ├── auth.py             # JWT认证处理
│   ├── config.py           # 配置管理
│   └── mail.py             # 邮件服务
├── models/                  # 数据库模型
│   └── user.py             # 用户模型
├── repository/              # 数据访问层
│   └── user_repo.py        # 用户数据操作
├── routers/                 # API路由
│   ├── auth_router.py      # 认证路由
│   └── name_router.py      # 取名路由
├── schemas/                 # Pydantic模型
│   ├── agent.py            # 大模型响应结构
│   ├── name.py             # 取名相关结构
│   └── user.py             # 用户相关结构
├── .env                    # 环境变量配置
├── alembic.ini             # Alembic配置
├── dependencies.py         # 依赖注入
├── main.py                 # 应用入口
└── requirements.txt        # 依赖列表
```

## 命名原则

系统遵循以下命名原则：

1. **发音优先**: 平仄协调、声调起伏自然，避免拗口和谐音歧义
2. **寓意深远**: 选取具有积极象征意义的意象，做到"名以载道"
3. **内涵厚重**: 从经典文献（《诗经》《楚辞》《论语》等）汲取灵感
4. **现代适配**: 兼顾当代语境与审美，避免生僻字
5. **个性化定制**: 根据用户需求提供5个候选方案

## 许可证

MIT License

## 注意事项

1. 确保 MySQL 服务已启动
2. 邮箱配置需正确设置，建议使用授权码而非密码
3. JWT_SECRET_KEY 应使用足够长的随机字符串，建议至少32位
4. DeepSeek API Key 需要在 DeepSeek 官网申请