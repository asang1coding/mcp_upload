with open('testfiles/pacoo1.png', 'rb') as f:
    content = f.read()
print(f"File size: {len(content)} bytes")
print(f"First 100 bytes: {content[:100]}")