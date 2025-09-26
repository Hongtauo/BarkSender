# BarkSender - Bark 消息推送工具

一个用于向 Bark 服务器发送推送通知消息的 Python 工具，支持训练完成通知、错误报警等多种消息模板。

## 📋 目录

- [功能特性](#功能特性)
- [安装](#安装)
- [配置](#配置)
- [使用方法](#使用方法)
- [API 参考](#api-参考)
- [错误处理](#错误处理)
- [安全说明](#安全说明)
- [贡献](#贡献)

## ✨ 功能特性

- 🚀 简单易用的 Bark 消息推送客户端
- 🔧 支持配置文件管理服务器信息
- 🔐 支持 HTTP Basic 认证
- 📦 内置常用消息模板（训练成功/失败通知）
- 🎨 支持自定义图标和消息样式
- ⚡ 自动 URL 编码处理
- 🛡️ 完善的错误处理机制

## 📦 安装

### 注意

请先按照 https://github.com/Finb/bark-server 配置bark-server

### 环境要求

- Python 3.7+
- pip

### 安装依赖

```bash
pip install -r requirements.txt
```

或手动安装依赖：

```bash
pip install requests PyYAML
```

## ⚙️ 配置

### 1. 创建配置文件

将 `configs.yaml.template` 复制为 `configs.yaml`：

```bash
cp configs.yaml.template configs.yaml
```

### 2. 编辑配置文件

打开 `configs.yaml` 并填入你的 Bark 服务器信息：

```yaml
server:
  bark-server-ip: "your_server_ip"       # 你的服务器IP地址
  bark-server-port: 8080                 # 服务器端口，默认8080
  bark-username: "your_username"         # HTTP Basic Auth用户名（可选）
  bark-password: "your_password"         # HTTP Basic Auth密码（可选）
```

**配置说明：**

- `bark-server-ip`: Bark 服务器的 IP 地址
- `bark-server-port`: Bark 服务器端口，通常为 8080
- `bark-username`: HTTP Basic 认证用户名（如果服务器启用了认证）
- `bark-password`: HTTP Basic 认证密码（如果服务器启用了认证）

## 🚀 使用方法

### 基本使用

```python
from BarkSender import BarkSender, BarkNotificationHelper, create_bark_sender_from_config

# 方法1: 从配置文件创建实例
bark_sender = create_bark_sender_from_config("configs.yaml", "your_device_token")

# 方法2: 直接创建实例
bark_sender = BarkSender(
    server_url="http://your_server_ip:8080",
    device_token="your_device_token",
    username="your_username",  # 可选
    password="your_password"   # 可选
)

# 发送简单消息
response = bark_sender.send("测试标题", "测试内容")
print(f"发送状态: {response.status_code}")
```

### 使用通知助手

```python
# 创建通知助手
helper = BarkNotificationHelper(bark_sender)

# 发送训练成功通知
helper.send_training_success("MyModel", "训练耗时: 2小时30分钟")

# 发送训练失败通知
helper.send_training_error("MyModel", "内存不足错误")

# 发送自定义通知
helper.send_general_notification("自定义标题", "自定义内容", "success")
```

### 发送带图标的消息

```python
# 发送带自定义图标的消息
response = bark_sender.send(
    title="🎉 任务完成",
    body="所有任务已成功完成！",
    icon="https://example.com/success.png"
)
```

### 命令行使用

直接运行脚本进行测试：

```bash
python BarkSender.py
```

**注意**: 需要先修改脚本底部的 `device_token` 为你的实际设备令牌。

## 📖 API 参考

### BarkSender 类

#### `__init__(server_url, device_token, username=None, password=None)`

初始化 Bark 发送器。

**参数：**

- `server_url` (str): Bark 服务器地址
- `device_token` (str): 设备令牌
- `username` (str, 可选): HTTP Basic Auth 用户名
- `password` (str, 可选): HTTP Basic Auth 密码

#### `send(title, body='', **kwargs)`

发送消息到 Bark 服务器。

**参数：**

- `title` (str): 消息标题
- `body` (str): 消息内容
- `**kwargs`: 其他参数，如 `icon`、`sound` 等

**返回：**

- `requests.Response`: HTTP 响应对象

### BarkNotificationHelper 类

#### `send_training_success(model_name="", details="")`

发送训练成功通知。

#### `send_training_error(model_name="", error_msg="")`

发送训练失败通知。

#### `send_general_notification(title, body, notification_type="success")`

发送通用通知。

### 工具函数

#### `create_bark_sender_from_config(config_path, device_token)`

从配置文件创建 BarkSender 实例。

#### `load_config(file_path)`

加载 YAML 配置文件。

## 🛠️ 错误处理

### 常见错误及解决方案

#### 1. HTTP 418 错误 ("I'm a teapot")

这通常表示服务器启用了防护机制：

- **原因**: 请求过于频繁、认证信息错误、或服务器配置问题
- **解决**: 检查认证信息、减少请求频率、联系服务器管理员

#### 2. 连接超时

```python
try:
    response = bark_sender.send("标题", "内容")
except requests.Timeout:
    print("请求超时，请检查网络连接和服务器状态")
```

#### 3. 认证失败

- 检查配置文件中的用户名和密码
- 确认服务器是否启用了 HTTP Basic 认证

#### 4. 配置文件错误

- 确保 `configs.yaml` 文件存在且格式正确
- 检查 YAML 语法是否正确

## 🔒 安全说明

### 敏感信息保护

1. **不要将敏感信息硬编码到代码中**

   - 设备令牌通过参数传入
   - 服务器信息通过配置文件管理
2. **保护配置文件**

   ```bash
   # 将配置文件添加到 .gitignore
   echo "configs.yaml" >> .gitignore
   ```
3. **环境变量支持**

   ```python
   import os
   device_token = os.getenv('BARK_DEVICE_TOKEN', 'default_token')
   ```

### 最佳实践

- 使用强密码进行 HTTP Basic 认证
- 定期更换设备令牌
- 在生产环境中使用 HTTPS
- 限制服务器访问权限

## 📁 项目结构

```
BarkSender/
├── BarkSender.py           # 主要代码文件
├── configs.yaml.template   # 配置文件模板
├── configs.yaml           # 实际配置文件（需要创建）
├── requirements.txt       # 依赖文件
├── README.md             # 项目说明文档
└── example.py            # 使用示例（可选）
```

## 🔧 开发和调试

### 启用调试信息

代码中已包含详细的错误信息输出，帮助诊断问题：

```python
try:
    response = bark_sender.send("标题", "内容")
    print(f"请求URL: {response.url}")
    print(f"响应状态: {response.status_code}")
except Exception as e:
    print(f"详细错误信息: {e}")
```

### 测试连接

```python
# 测试服务器连接
try:
    response = bark_sender.send("连接测试", "如果收到此消息，说明连接正常")
    print("连接测试成功！")
except Exception as e:
    print(f"连接测试失败: {e}")
```

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

1. Fork 本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。
