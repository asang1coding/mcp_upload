import base64
with open('d:/pj/python/mcp_upload/testfiles/pacoo1.png', 'rb') as f:
    print(base64.b64encode(f.read()).decode('utf-8'))