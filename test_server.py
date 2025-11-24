import pytest
import asyncio
from pathlib import Path
from mcp_upload_server.server import create_server
from mcp_upload_server.config import ServerConfig
import tempfile

async def get_test_server():
    # 创建临时目录
    temp_dir = tempfile.mkdtemp()
    
    # 创建配置
    config = ServerConfig(upload_root=Path(temp_dir))
    config.prepare()
    
    # 创建服务器
    server = create_server(config)
    
    # 启动服务器
    server_task = asyncio.create_task(server.run())
    
    # 等待服务器启动
    await asyncio.sleep(0.5)
    
    # 返回服务器、临时目录和服务器任务
    return server, temp_dir, server_task

async def stop_test_server(server_task, temp_dir):
    # 停止服务器
    server_task.cancel()
    try:
        await server_task
    except asyncio.CancelledError:
        pass
    
    # 删除临时目录
    import shutil
    shutil.rmtree(temp_dir)

@pytest.mark.asyncio
async def test_upload_file_utf8():
    server, temp_dir, server_task = await get_test_server()
    
    try:
        # 测试上传UTF-8文本文件
        result = await server.upload_file(
            filename="test.txt",
            content="Hello, World!",
            encoding="utf-8",
            overwrite=False
        )
        
        # 验证文件是否创建
        assert Path(result).exists()
        assert Path(result).read_text() == "Hello, World!"
        assert Path(result).parent == Path(temp_dir)
    finally:
        # 停止服务器
        await stop_test_server(server_task, temp_dir)

@pytest.mark.asyncio
async def test_upload_file_base64():
    server, temp_dir, server_task = await get_test_server()
    
    try:
        # 测试上传Base64编码的文件
        result = await server.upload_file(
            filename="test.bin",
            content="SGVsbG8sIFdvcmxkIQ==",
            encoding="base64",
            overwrite=False
        )
        
        # 验证文件是否创建
        assert Path(result).exists()
        assert Path(result).read_bytes() == b"Hello, World!"
        assert Path(result).parent == Path(temp_dir)
    finally:
        # 停止服务器
        await stop_test_server(server_task, temp_dir)

@pytest.mark.asyncio
async def test_upload_file_overwrite():
    server, temp_dir, server_task = await get_test_server()
    
    try:
        # 先上传一个文件
        await server.upload_file(
            filename="test.txt",
            content="Hello, World!",
            encoding="utf-8",
            overwrite=False
        )
        
        # 再上传同一个文件，覆盖它
        result = await server.upload_file(
            filename="test.txt",
            content="Hello, New World!",
            encoding="utf-8",
            overwrite=True
        )
        
        # 验证文件是否被覆盖
        assert Path(result).exists()
        assert Path(result).read_text() == "Hello, New World!"
    finally:
        # 停止服务器
        await stop_test_server(server_task, temp_dir)

@pytest.mark.asyncio
async def test_upload_file_invalid_path():
    server, temp_dir, server_task = await get_test_server()
    
    try:
        # 测试上传到无效路径（包含..）
        with pytest.raises(ValueError):
            await server.upload_file(
                filename="../test.txt",
                content="Hello, World!",
                encoding="utf-8",
                overwrite=False
            )
    finally:
        # 停止服务器
        await stop_test_server(server_task, temp_dir)

@pytest.mark.asyncio
async def test_upload_file_absolute_path():
    server, temp_dir, server_task = await get_test_server()
    
    try:
        # 测试上传到绝对路径
        with pytest.raises(ValueError):
            await server.upload_file(
                filename="/test.txt",
                content="Hello, World!",
                encoding="utf-8",
                overwrite=False
            )
    finally:
        # 停止服务器
        await stop_test_server(server_task, temp_dir)

@pytest.mark.asyncio
async def test_upload_file_empty_filename():
    server, temp_dir, server_task = await get_test_server()
    
    try:
        # 测试上传空文件名
        with pytest.raises(ValueError):
            await server.upload_file(
                filename="",
                content="Hello, World!",
                encoding="utf-8",
                overwrite=False
            )
    finally:
        # 停止服务器
        await stop_test_server(server_task, temp_dir)

@pytest.mark.asyncio
async def test_upload_file_empty_content():
    server, temp_dir, server_task = await get_test_server()
    
    try:
        # 测试上传空内容
        result = await server.upload_file(
            filename="empty.txt",
            content="",
            encoding="utf-8",
            overwrite=False
        )
        
        # 验证文件是否创建且为空
        assert Path(result).exists()
        assert Path(result).read_text() == ""
    finally:
        # 停止服务器
        await stop_test_server(server_task, temp_dir)

@pytest.mark.asyncio
async def test_upload_file_invalid_base64():
    server, temp_dir, server_task = await get_test_server()
    
    try:
        # 测试上传无效的Base64编码
        with pytest.raises(ValueError):
            await server.upload_file(
                filename="test.bin",
                content="InvalidBase64",
                encoding="base64",
                overwrite=False
            )
    finally:
        # 停止服务器
        await stop_test_server(server_task, temp_dir)
