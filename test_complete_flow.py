#!/usr/bin/env python3
"""
测试完整的视频生成流程
"""

import os
import time
from volcenginesdkarkruntime import Ark
from dotenv import load_dotenv

load_dotenv()

def test_complete_flow():
    """测试完整的视频生成流程"""
    api_key = os.environ.get("ARK_API_KEY")
    if not api_key:
        print("错误: 未配置ARK_API_KEY环境变量")
        return
    
    try:
        # 初始化客户端
        client = Ark(api_key=api_key)
        print(f"✅ Ark客户端初始化成功")
        
        # 测试完整的视频生成流程
        print("\n🔍 测试完整的视频生成流程:")
        try:
            # 创建任务
            print("----- 创建任务 -----")
            create_result = client.content_generation.tasks.create(
                model="doubao-seedance-1-0-pro-250528",
                content=[{"text":"多个镜头。一名侦探进入一间光线昏暗的房间。他检查桌上的线索，手里拿起桌上的某个物品。镜头转向他正在思索。 --ratio 16:9","type":"text"}]
            )
            print(f"创建任务结果: {create_result}")
            
            # 轮询查询任务状态
            print("----- 轮询查询任务状态 -----")
            task_id = create_result.id
            max_retries = 60  # 最大重试次数
            retry_count = 0
            
            while retry_count < max_retries:
                get_result = client.content_generation.tasks.get(task_id=task_id)
                status = get_result.status
                
                if status == "succeeded":
                    print("----- 任务成功 -----")
                    print(get_result)
                    
                    # 提取视频URL
                    video_url = None
                    if hasattr(get_result, 'data') and get_result.data:
                        if hasattr(get_result.data, 'url'):
                            video_url = get_result.data.url
                        elif hasattr(get_result.data, 'video_url'):
                            video_url = get_result.data.video_url
                        elif hasattr(get_result.data, 'download_url'):
                            video_url = get_result.data.download_url
                    
                    print(f"✅ 视频生成成功!")
                    print(f"📹 视频URL: {video_url}")
                    break
                    
                elif status == "failed":
                    print("----- 任务失败 -----")
                    error_msg = getattr(get_result, 'error', '未知错误')
                    print(f"❌ 错误: {error_msg}")
                    break
                    
                else:
                    print(f"⏳ 当前状态: {status}, 1秒后重试...")
                    retry_count += 1
                    time.sleep(1)
            
            # 如果超过最大重试次数
            if retry_count >= max_retries:
                print(f"⏰ 任务在{max_retries}秒内未完成")
            
        except Exception as e:
            print(f"❌ API调用失败: {e}")
            
    except Exception as e:
        print(f"❌ Ark客户端初始化失败: {e}")

if __name__ == "__main__":
    test_complete_flow() 