import base64
with open('testfiles/pacoo1.png', 'rb') as f:
    content = base64.b64encode(f.read()).decode('utf-8')
print(content)