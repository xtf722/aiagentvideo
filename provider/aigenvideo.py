from typing import Any
from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError
from tools.aigenvideo import AigenvideoTool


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