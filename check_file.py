with open('d:/pj/python/mcp_upload/testfiles/pacoo1.png', 'rb') as f:
    content = f.read()
    print(f"File size: {len(content)} bytes")
    print(f"First 100 bytes: {content[:100]}")
    print(f"Is PNG file? {content.startswith(b'\x89PNG\r\n\x1a\n')}")