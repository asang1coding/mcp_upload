import binascii

# 读取十六进制字符串
with open('testfiles/test_image.png', 'r') as f:
    hex_content = f.read().strip()

# 转换为二进制数据
binary_content = binascii.unhexlify(hex_content)

# 写入实际的 PNG 文件
with open('testfiles/test_image.png', 'wb') as f:
    f.write(binary_content)

print("已将十六进制字符串转换为实际的 PNG 文件。")