#!/usr/bin/env python3
"""
测试火山引擎content_generation.tasks方法
"""

import os
from volcenginesdkarkruntime import Ark
from dotenv import load_dotenv

load_dotenv()

def test_tasks():
    """测试content_generation.tasks方法"""
    api_key = os.environ.get("ARK_API_KEY")
    if not api_key:
        print("错误: 未配置ARK_API_KEY环境变量")
        return
    
    try:
        # 初始化客户端
        client = Ark(api_key=api_key)
        print(f"✅ Ark客户端初始化成功")
        
        # 测试content_generation.tasks方法
        print("\n🔍 测试content_generation.tasks方法:")
        try:
            # 查看tasks方法的详细信息
            tasks = client.content_generation.tasks
            print(f"tasks类型: {type(tasks)}")
            print(f"tasks属性: {dir(tasks)}")
            
            # 尝试调用tasks
            response = client.content_generation.tasks(
                model="your_model_id",
                prompt="Generate a short video description"
            )
            print(f"✅ tasks调用成功: {type(response)}")
            print(f"响应内容: {response}")
            
        except Exception as e:
            print(f"❌ tasks调用失败: {e}")
            
    except Exception as e:
        print(f"❌ Ark客户端初始化失败: {e}")

if __name__ == "__main__":
    test_tasks() 