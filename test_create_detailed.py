#!/usr/bin/env python3
"""
详细测试火山引擎content_generation.tasks.create方法
"""

import os
import inspect
from volcenginesdkarkruntime import Ark
from dotenv import load_dotenv

load_dotenv()

def test_create_detailed():
    """详细测试content_generation.tasks.create方法"""
    api_key = os.environ.get("ARK_API_KEY")
    if not api_key:
        print("错误: 未配置ARK_API_KEY环境变量")
        return
    
    try:
        # 初始化客户端
        client = Ark(api_key=api_key)
        print(f"✅ Ark客户端初始化成功")
        
        # 测试content_generation.tasks.create方法
        print("\n🔍 详细测试content_generation.tasks.create方法:")
        try:
            # 查看create方法的详细信息
            create_method = client.content_generation.tasks.create
            print(f"create方法类型: {type(create_method)}")
            
            # 查看方法的签名
            sig = inspect.signature(create_method)
            print(f"create方法签名: {sig}")
            
            # 查看方法的文档
            doc = create_method.__doc__
            if doc:
                print(f"create方法文档: {doc}")
            
            # 尝试不同的参数组合
            print("\n🔍 尝试不同的参数组合:")
            
            # 尝试只传model
            try:
                response = client.content_generation.tasks.create(
                    model="your_model_id"
                )
                print(f"✅ 只传model成功: {type(response)}")
                print(f"响应内容: {response}")
            except Exception as e:
                print(f"❌ 只传model失败: {e}")
            
            # 尝试传json参数
            try:
                response = client.content_generation.tasks.create(
                    json={
                        "model": "your_model_id",
                        "prompt": "Generate a short video description"
                    }
                )
                print(f"✅ 传json参数成功: {type(response)}")
                print(f"响应内容: {response}")
            except Exception as e:
                print(f"❌ 传json参数失败: {e}")
            
        except Exception as e:
            print(f"❌ create调用失败: {e}")
            
    except Exception as e:
        print(f"❌ Ark客户端初始化失败: {e}")

if __name__ == "__main__":
    test_create_detailed() 