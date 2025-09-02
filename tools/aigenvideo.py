from typing import Any
from dify_plugin import Tool, ToolProvider
from dify_plugin.entities.tool import ToolInvokeMessage
from dify_plugin.errors.tool import ToolProviderCredentialValidationError
from collections.abc import Generator
import os
import time
import re
import requests
from volcenginesdkarkruntime import Ark
from dotenv import load_dotenv
load_dotenv()

class ToolInvokeError(Exception):
    pass

class AigenvideoTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        print("tool_parameters:", tool_parameters)
        
        # 获取参数
        model = tool_parameters.get("model")
        content = tool_parameters.get("content")
        callback_url = tool_parameters.get("callback_url")
        resolution = tool_parameters.get("resolution", "720p")
        ratio = tool_parameters.get("ratio")
        duration = tool_parameters.get("duration", 5)
        framepersecond = tool_parameters.get("framepersecond")
        watermark = tool_parameters.get("watermark", False)
        seed = tool_parameters.get("seed", -1)
        camerafixed = tool_parameters.get("camerafixed", False)
        
        # 验证必填参数
        if not model or not content:
            raise ToolInvokeError("'model' 和 'content' 为必填参数")

        # 获取API密钥（已在provider中验证过）
        api_key = os.environ.get("ARK_API_KEY")
        if not api_key:
            raise ToolInvokeError("未配置ARK_API_KEY环境变量")
            
        try:
            client = Ark(api_key=api_key)
        except Exception as e:
            raise ToolInvokeError(f"Ark客户端初始化失败: {e}")

        try:
            # 构建content参数，根据成功案例的格式
            content_data = [{"text": content, "type": "text"}]
            
            # 如果有ratio参数，添加到content的text中
            if ratio:
                content_data[0]["text"] += f" --ratio {ratio}"
            
            # 使用content_generation.tasks.create方法进行视频生成
            create_result = client.content_generation.tasks.create(
                model=model,
                content=content_data
            )
            
            print(f"创建任务结果: {create_result}")
            
            # 轮询查询任务状态
            print("----- 轮询查询任务状态 -----")
            task_id = create_result.id
            max_retries = 60  # 最大重试次数，避免无限等待
            retry_count = 0
            
            while retry_count < max_retries:
                get_result = client.content_generation.tasks.get(task_id=task_id)
                status = get_result.status
                
                if status == "succeeded":
                    print("----- 任务成功 -----")
                    print(get_result)
                    
                    # 1. 正确解析URL：从响应中提取video_url
                    video_url = self._extract_video_url(get_result)
                    
                    # # 2. 检查URL访问性：验证URL是否可以被其他用户访问
                    # url_info = self._check_url_accessibility(video_url)
                    
                    # 返回成功结果
                    result_data = {
                        "result": "视频生成成功",
                        "task_id": task_id,
                        "status": "succeeded",
                        "video_url": video_url,
                        # "url_info": url_info
                    }
                    
                    yield self.create_json_message(result_data)
                    break
                    
                elif status == "failed":
                    print("----- 任务失败 -----")
                    error_msg = getattr(get_result, 'error', '未知错误')
                    print(f"错误: {error_msg}")
                    
                    yield self.create_json_message({
                        "result": "视频生成失败",
                        "task_id": task_id,
                        "status": "failed",
                        "error": str(error_msg),
                        "response": str(get_result)
                    })
                    break
                    
                else:
                    print(f"当前状态: {status}, 1秒后重试...")
                    retry_count += 1
                    time.sleep(1)
            
            # 如果超过最大重试次数
            if retry_count >= max_retries:
                yield self.create_json_message({
                    "result": "视频生成超时",
                    "task_id": task_id,
                    "status": "timeout",
                    "message": f"任务在{max_retries}秒内未完成",
                    "response": str(get_result)
                })
                
        except Exception as e:
            raise ToolInvokeError(f"火山引擎视频生成API请求失败: {e}")

    def _extract_video_url(self, get_result) -> str:
        """正确解析URL：从响应中提取video_url"""
        video_url = None
        
        # 方法1: 从响应字符串中提取video_url（使用正则表达式）
        response_str = str(get_result)
        if 'video_url=' in response_str:
            url_match = re.search(r"video_url='([^']+)'", response_str)
            if url_match:
                video_url = url_match.group(1)
                print(f"✅ 从响应字符串中提取到video_url: {video_url}")
                return video_url
        
        # # 方法2: 从data属性中获取
        # if hasattr(get_result, 'data') and get_result.data:
        #     if hasattr(get_result.data, 'video_url'):
        #         video_url = get_result.data.video_url
        #         print(f"✅ 从data.video_url中获取到URL: {video_url}")
        #         return video_url
        #     elif hasattr(get_result.data, 'url'):
        #         video_url = get_result.data.url
        #         print(f"✅ 从data.url中获取到URL: {video_url}")
        #         return video_url
        #     elif hasattr(get_result.data, 'download_url'):
        #         video_url = get_result.data.download_url
        #         print(f"✅ 从data.download_url中获取到URL: {video_url}")
        #         return video_url
        
        # print("❌ 未能提取到video_url")
        # return None

    def _check_url_accessibility(self, video_url: str) -> dict:
        """检查URL访问性：验证URL是否可以被其他用户访问"""
        url_info = {
            "url": video_url,
            "is_temporary": False,
            "accessible": False,
            "status_code": None,
            "content_type": None,
            "file_size": None,
            "error": None
        }
        
        if not video_url:
            url_info["error"] = "URL为空"
            return url_info
        
        # 检查是否是临时URL（包含签名参数）
        temporary_indicators = ['X-Tos-', 'X-Amz-', 'signature', 'token', 'expires', 'Expires']
        url_info["is_temporary"] = any(indicator in video_url for indicator in temporary_indicators)
        
        # 检查URL是否可公开访问
        try:
            response = requests.head(video_url, timeout=10)
            url_info["accessible"] = response.status_code == 200
            url_info["status_code"] = response.status_code
            url_info["content_type"] = response.headers.get('content-type', '未知')
            url_info["file_size"] = response.headers.get('content-length', '未知')
            
            print(f"✅ URL访问性检查完成: 状态码={response.status_code}, 可访问={url_info['accessible']}")
            
        except Exception as e:
            url_info["error"] = str(e)
            print(f"❌ URL访问性检查失败: {e}")
        
        return url_info


class AigenvideoToolProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        # 检查环境变量中的API密钥
        import os
        api_key = os.environ.get("ARK_API_KEY")
        if not api_key:
            raise ToolProviderCredentialValidationError("未配置ARK_API_KEY环境变量")
        
        # 尝试初始化Ark客户端来验证API密钥
        try:
            from volcenginesdkarkruntime import Ark
            client = Ark(api_key=api_key)
            # 可以添加一个简单的API调用来验证密钥是否有效
            # 这里暂时只验证客户端能否正常初始化
        except Exception as e:
            raise ToolProviderCredentialValidationError(f"API密钥验证失败: {e}")
    
    def _get_tools(self) -> list[AigenvideoTool]:
        return [AigenvideoTool()]
