import base64
import asyncio
from mcp_upload_server.server import create_server
from mcp_upload_server.config import ServerConfig

# 读取 PNG 文件的二进制内容
with open('testfiles/test_image.png', 'rb') as f:
    binary_content = f.read()

# 使用 base64 编码
base64_content = base64.b64encode(binary_content).decode('utf-8')

# 创建服务器实例
config = ServerConfig.from_env()
config.prepare()
server = create_server(config)

# 调用 upload_file 方法
async def upload():
    # 获取 upload_file 函数
    upload_file_func = server.tools['upload_file']
    # 调用函数，传入参数
    result = await upload_file_func(ctx=None, filename='test_image.png', content=base64_content, encoding='base64', overwrite=True)
    print(f"上传结果：{result}")

# 运行上传任务
asyncio.run(upload())