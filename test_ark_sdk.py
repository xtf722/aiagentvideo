#!/usr/bin/env python3
"""
测试火山引擎SDK用法的脚本
"""

import os
from volcenginesdkarkruntime import Ark
from dotenv import load_dotenv

load_dotenv()

def test_ark_sdk():
    """测试Ark SDK的基本功能"""
    api_key = os.environ.get("ARK_API_KEY")
    if not api_key:
        print("错误: 未配置ARK_API_KEY环境变量")
        return
    
    try:
        # 初始化客户端
        client = Ark(api_key=api_key)
        print(f"✅ Ark客户端初始化成功")
        
        # 查看客户端的所有属性和方法
        print("\n📋 Ark客户端的所有属性:")
        for attr in dir(client):
            if not attr.startswith('_'):
                print(f"  - {attr}")
        
        # 尝试调用chat方法
        print("\n🔍 测试chat方法:")
        try:
            response = client.chat(
                model="your_model_id",
                messages=[{"role": "user", "content": "Hello"}]
            )
            print(f"✅ chat方法调用成功: {type(response)}")
            print(f"响应内容: {response}")
        except Exception as e:
            print(f"❌ chat方法调用失败: {e}")
        
        # 尝试其他可能的方法
        print("\n🔍 测试其他可能的方法:")
        for method_name in ['generate', 'create', 'call', 'invoke']:
            if hasattr(client, method_name):
                print(f"✅ 找到方法: {method_name}")
                try:
                    # 这里只是测试方法是否存在，不实际调用
                    method = getattr(client, method_name)
                    print(f"  - 方法类型: {type(method)}")
                except Exception as e:
                    print(f"  - 获取方法失败: {e}")
            else:
                print(f"❌ 未找到方法: {method_name}")
                
    except Exception as e:
        print(f"❌ Ark客户端初始化失败: {e}")

if __name__ == "__main__":
    test_ark_sdk() 