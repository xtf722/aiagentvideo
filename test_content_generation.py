#!/usr/bin/env python3
"""
测试火山引擎content_generation方法
"""

import os
from volcenginesdkarkruntime import Ark
from dotenv import load_dotenv

load_dotenv()

def test_content_generation():
    """测试content_generation方法"""
    api_key = os.environ.get("ARK_API_KEY")
    if not api_key:
        print("错误: 未配置ARK_API_KEY环境变量")
        return
    
    try:
        # 初始化客户端
        client = Ark(api_key=api_key)
        print(f"✅ Ark客户端初始化成功")
        
        # 测试content_generation方法
        print("\n🔍 测试content_generation方法:")
        try:
            # 查看content_generation方法的详细信息
            content_gen = client.content_generation
            print(f"content_generation类型: {type(content_gen)}")
            print(f"content_generation属性: {dir(content_gen)}")
            
            # 尝试调用content_generation
            response = client.content_generation(
                model="your_model_id",
                prompt="Generate a short video description"
            )
            print(f"✅ content_generation调用成功: {type(response)}")
            print(f"响应内容: {response}")
            
        except Exception as e:
            print(f"❌ content_generation调用失败: {e}")
            
    except Exception as e:
        print(f"❌ Ark客户端初始化失败: {e}")

if __name__ == "__main__":
    test_content_generation() 