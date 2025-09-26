#!/usr/bin/env python3
"""
BarkSender 使用示例
演示如何使用 BarkSender 发送各种类型的通知消息
"""

import os
from BarkSender import BarkSender, BarkNotificationHelper, create_bark_sender_from_config


def example_basic_usage():
    """基本使用示例"""
    print("=" * 50)
    print("基本使用示例")
    print("=" * 50)
    
    # 方法1: 直接创建实例
    bark_sender = BarkSender(
        server_url="http://your_server_ip:8080",
        device_token="your_device_token",
        username="your_username",  # 可选
        password="your_password"   # 可选
    )
    
    try:
        # 发送简单消息
        response = bark_sender.send("测试标题", "这是一条测试消息")
        print(f"消息发送成功，状态码: {response.status_code}")
    except Exception as e:
        print(f"发送失败: {e}")


def example_config_file_usage():
    """配置文件使用示例"""
    print("=" * 50)
    print("配置文件使用示例")
    print("=" * 50)
    
    try:
        # 从配置文件创建实例
        bark_sender = create_bark_sender_from_config(
            "configs.yaml", 
            "your_device_token"
        )
        
        # 发送消息
        response = bark_sender.send("配置文件测试", "使用配置文件创建的实例")
        print(f"消息发送成功，状态码: {response.status_code}")
        
    except FileNotFoundError:
        print("配置文件未找到，请确保 configs.yaml 存在")
    except Exception as e:
        print(f"发送失败: {e}")


def example_notification_helper():
    """通知助手使用示例"""
    print("=" * 50)
    print("通知助手使用示例")
    print("=" * 50)
    
    try:
        # 创建 BarkSender 实例
        bark_sender = create_bark_sender_from_config(
            "configs.yaml", 
            "your_device_token"
        )
        
        # 创建通知助手
        helper = BarkNotificationHelper(bark_sender)
        
        # 1. 发送训练成功通知
        print("发送训练成功通知...")
        response = helper.send_training_success(
            model_name="ResNet50", 
            details="训练耗时: 3小时15分钟\\n准确率: 95.6%"
        )
        print(f"训练成功通知发送状态: {response.status_code}")
        
        # 2. 发送训练失败通知
        print("发送训练失败通知...")
        response = helper.send_training_error(
            model_name="BERT", 
            error_msg="CUDA内存不足，建议减少batch size"
        )
        print(f"训练失败通知发送状态: {response.status_code}")
        
        # 3. 发送自定义通知
        print("发送自定义通知...")
        response = helper.send_general_notification(
            title="数据处理完成",
            body="共处理了1000个文件，用时30分钟",
            notification_type="success"
        )
        print(f"自定义通知发送状态: {response.status_code}")
        
    except Exception as e:
        print(f"通知助手示例失败: {e}")


def example_custom_icons():
    """自定义图标示例"""
    print("=" * 50)
    print("自定义图标示例")
    print("=" * 50)
    
    try:
        bark_sender = create_bark_sender_from_config(
            "configs.yaml", 
            "your_device_token"
        )
        
        # 发送带自定义图标的消息
        custom_icon_url = "https://example.com/my-icon.png"
        response = bark_sender.send(
            title="🚀 部署完成",
            body="应用已成功部署到生产环境",
            icon=custom_icon_url,
            sound="gotosleep"  # 自定义声音
        )
        
        print(f"自定义图标消息发送状态: {response.status_code}")
        
    except Exception as e:
        print(f"自定义图标示例失败: {e}")


def example_environment_variables():
    """环境变量使用示例"""
    print("=" * 50)
    print("环境变量使用示例")
    print("=" * 50)
    
    # 从环境变量获取配置
    server_url = os.getenv('BARK_SERVER_URL', 'http://localhost:8080')
    device_token = os.getenv('BARK_DEVICE_TOKEN', 'your_device_token')
    username = os.getenv('BARK_USERNAME')
    password = os.getenv('BARK_PASSWORD')
    
    print(f"服务器地址: {server_url}")
    print(f"设备令牌: {device_token[:10]}..." if len(device_token) > 10 else device_token)
    print(f"用户名: {username}")
    print(f"密码: {'*' * len(password) if password else None}")
    
    try:
        bark_sender = BarkSender(
            server_url=server_url,
            device_token=device_token,
            username=username,
            password=password
        )
        
        response = bark_sender.send(
            "环境变量测试",
            "使用环境变量配置的消息推送"
        )
        
        print(f"环境变量配置消息发送状态: {response.status_code}")
        
    except Exception as e:
        print(f"环境变量示例失败: {e}")


def example_error_handling():
    """错误处理示例"""
    print("=" * 50)
    print("错误处理示例")
    print("=" * 50)
    
    # 故意使用错误的配置来演示错误处理
    try:
        bark_sender = BarkSender(
            server_url="http://invalid-server:8080",
            device_token="invalid_token"
        )
        
        response = bark_sender.send("测试", "这条消息不会发送成功")
        
    except Exception as e:
        print(f"预期的错误: {e}")
        print("这是正常的，因为我们使用了无效的服务器地址")


if __name__ == "__main__":
    """运行所有示例"""
    
    print("BarkSender 使用示例")
    print("请在运行前确保正确配置了 configs.yaml 文件")
    print("或设置了相应的环境变量")
    print()
    
    # 运行各种示例
    examples = [
        example_basic_usage,
        example_config_file_usage,
        example_notification_helper,
        example_custom_icons,
        example_environment_variables,
        example_error_handling
    ]
    
    for example_func in examples:
        try:
            example_func()
            print()
        except Exception as e:
            print(f"示例 {example_func.__name__} 运行失败: {e}")
            print()
    
    print("=" * 50)
    print("所有示例运行完成")
    print("=" * 50)