import pytest
from pathlib import Path
from mcp_upload_server.server import _resolve_target
from mcp_upload_server.config import ServerConfig
import tempfile

def test_resolve_target():
    # 创建临时目录
    with tempfile.TemporaryDirectory() as temp_dir:
        root = Path(temp_dir)
        
        # 测试解析相对路径
        target = _resolve_target(root, "test.txt")
        assert target == root / "test.txt"
        
        # 测试解析子目录路径
        target = _resolve_target(root, "subdir/test.txt")
        assert target == root / "subdir" / "test.txt"
        
        # 测试解析绝对路径（应该抛出异常）
        with pytest.raises(ValueError):
            _resolve_target(root, "/test.txt")
        
        # 测试解析包含..的路径（应该抛出异常）
        with pytest.raises(ValueError):
            _resolve_target(root, "../test.txt")
        
        # 测试解析包含空部分的路径（应该抛出异常）
        with pytest.raises(ValueError):
            _resolve_target(root, "test//txt")
        
        # 测试解析空文件名（应该抛出异常）
        with pytest.raises(ValueError):
            _resolve_target(root, "")
        
        # 测试解析包含多个..的路径（应该抛出异常）
        with pytest.raises(ValueError):
            _resolve_target(root, "../../test.txt")
        
        # 测试解析当前目录路径
        target = _resolve_target(root, "./test.txt")
        assert target == root / "test.txt"
        
        # 测试解析深层子目录路径
        target = _resolve_target(root, "subdir1/subdir2/subdir3/test.txt")
        assert target == root / "subdir1" / "subdir2" / "subdir3" / "test.txt"
