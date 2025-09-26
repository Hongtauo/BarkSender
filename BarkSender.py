"""
Bark消息推送工具
用于向Bark服务器发送推送通知消息
"""

import yaml
import os
import sys
import requests
from urllib.parse import quote
from requests.auth import HTTPBasicAuth
from typing import Optional, Dict, Any


class BarkSender:
    """Bark消息推送客户端"""
    
    def __init__(self, server_url: str, device_token: str, username: Optional[str] = None, password: Optional[str] = None):
        """
        初始化Bark发送器
        
        Args:
            server_url: Bark服务器地址，例如 http://ip:8080
            device_token: 设备token
            username: HTTP Basic Auth用户名（可选）
            password: HTTP Basic Auth密码（可选）
        """
        self.server_url = server_url.rstrip('/')
        self.device_token = device_token
        self.username = username
        self.password = password

    def send(self, title: str, body: str = '', **kwargs) -> requests.Response:
        """
        发送消息到Bark服务器
        
        Args:
            title: 消息标题
            body: 消息内容
            **kwargs: 其他参数，如icon、sound等
            
        Returns:
            requests.Response: HTTP响应对象
            
        Raises:
            requests.RequestException: 请求失败时抛出异常
        """
        try:
            # URL编码设备token
            token_encoded = quote(self.device_token)
            url = f"{self.server_url}/{token_encoded}"

            # 构建查询参数
            params = {'title': title, 'body': body}
            params.update(kwargs)

            # 对参数进行URL编码
            params_encoded = {k: quote(str(v)) for k, v in params.items()}

            # 构建完整URL
            query_str = '&'.join(f"{k}={v}" for k, v in params_encoded.items())
            full_url = f"{url}?{query_str}"

            # 设置HTTP Basic认证
            auth = HTTPBasicAuth(self.username, self.password) if self.username and self.password else None

            # 发送请求
            response = requests.get(full_url, auth=auth, timeout=10)
            response.raise_for_status()
            return response
            
        except requests.RequestException as e:
            print(f"发送消息失败: {e}，请检查是否设置了账户和密码")
            raise

def load_config(file_path: str) -> Dict[str, Any]:
    """
    加载YAML配置文件
    
    Args:
        file_path: 配置文件路径
        
    Returns:
        Dict: 配置字典
        
    Raises:
        FileNotFoundError: 配置文件不存在
        yaml.YAMLError: YAML格式错误
    """
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            config = yaml.safe_load(file)
        return config
    except FileNotFoundError:
        print(f"配置文件未找到: {file_path}")
        raise
    except yaml.YAMLError as e:
        print(f"配置文件格式错误: {e}")
        raise


def create_bark_sender_from_config(config_path: str, device_token: str) -> BarkSender:
    """
    从配置文件创建BarkSender实例
    
    Args:
        config_path: 配置文件路径
        device_token: 设备token
        
    Returns:
        BarkSender: 配置好的BarkSender实例
    """
    config = load_config(config_path)
    bark_config = config.get('server', {})
    
    server_ip = bark_config.get('bark-server-ip')
    server_port = bark_config.get('bark-server-port')
    
    if not server_ip or not server_port:
        raise ValueError("配置文件中缺少服务器IP或端口配置")
    
    server_url = f"http://{server_ip}:{server_port}"
    username = bark_config.get('bark-username')
    password = bark_config.get('bark-password')
    
    return BarkSender(server_url, device_token, username, password)


class BarkNotificationHelper:
    """Bark通知助手，提供常用的消息模板"""
    
    # 预定义图标URL
    ICONS = {
        'success': "https://hongtauo.github.io/MyIcons/states/training_success.png",
        'error': "https://hongtauo.github.io/MyIcons/states/training_error.png",
        'general_success': "https://hongtauo.github.io/MyIcons/states/success.png",
        'general_error': "https://hongtauo.github.io/MyIcons/states/error.png"
    }
    
    def __init__(self, bark_sender: BarkSender):
        """
        初始化通知助手
        
        Args:
            bark_sender: BarkSender实例
        """
        self.bark_sender = bark_sender
    
    def send_training_success(self, model_name: str = "", details: str = ""):
        """发送训练成功通知"""
        title = f"🎉 训练完成 - {model_name}" if model_name else "🎉 训练完成"
        body = f"模型训练成功完成！\n{details}" if details else "模型训练成功完成！"
        return self.bark_sender.send(title, body, icon=self.ICONS['success'])
    
    def send_training_error(self, model_name: str = "", error_msg: str = ""):
        """发送训练失败通知"""
        title = f"❌ 训练失败 - {model_name}" if model_name else "❌ 训练失败"
        body = f"模型训练出现错误！\n错误信息: {error_msg}" if error_msg else "模型训练出现错误！"
        return self.bark_sender.send(title, body, icon=self.ICONS['error'])
    
    def send_general_notification(self, title: str, body: str, notification_type: str = 'success'):
        """发送通用通知"""
        icon = self.ICONS.get(f'general_{notification_type}', self.ICONS['general_success'])
        return self.bark_sender.send(title, body, icon=icon)


if __name__ == "__main__":
    """主函数：演示如何使用BarkSender"""
    try:
        # 配置文件路径
        config_path = "configs.yaml"
        
        # 设备token（请替换为您的实际token）
        device_token = "<your_device_token>"
        
        # 创建BarkSender实例
        bark_sender = create_bark_sender_from_config(config_path, device_token)
        
        # 创建通知助手
        helper = BarkNotificationHelper(bark_sender)
        
        # 发送测试消息
        print("发送训练成功通知...")
        response = helper.send_training_success("TestModel", "训练耗时: 2小时30分钟")
        print(f"消息发送状态: {response.status_code}")
        
        # 发送自定义消息
        print("发送自定义通知...")
        response = helper.send_general_notification("测试通知", "这是一条测试消息", "success")
        print(f"消息发送状态: {response.status_code}")
        
    except Exception as e:
        print(f"发送消息时出现错误: {e}")

