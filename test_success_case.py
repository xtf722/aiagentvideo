#!/usr/bin/env python3
"""
测试成功案例的API调用格式
"""

import os
from volcenginesdkarkruntime import Ark
from dotenv import load_dotenv

load_dotenv()

def test_success_case():
    """测试成功案例的API调用格式"""
    api_key = os.environ.get("ARK_API_KEY")
    if not api_key:
        print("错误: 未配置ARK_API_KEY环境变量")
        return
    
    try:
        # 初始化客户端
        client = Ark(api_key=api_key)
        print(f"✅ Ark客户端初始化成功")
        
        # 测试成功案例的API调用格式
        print("\n🔍 测试成功案例的API调用格式:")
        try:
            # 使用成功案例的格式
            resp = client.content_generation.tasks.create(
                model="doubao-seedance-1-0-pro-250528",
                content=[{"text":"多个镜头。一名侦探进入一间光线昏暗的房间。他检查桌上的线索，手里拿起桌上的某个物品。镜头转向他正在思索。 --ratio 16:9","type":"text"}]
            )
            print(f"✅ API调用成功: {type(resp)}")
            print(f"响应内容: {resp}")
            
        except Exception as e:
            print(f"❌ API调用失败: {e}")
            
    except Exception as e:
        print(f"❌ Ark客户端初始化失败: {e}")

if __name__ == "__main__":
    test_success_case() 