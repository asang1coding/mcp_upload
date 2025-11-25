import os

directory = 'd:/pj/trae/Placoo/'
if os.path.exists(directory):
    print(f"Directory exists: {directory}")
    print(f"Files in directory: {os.listdir(directory)}")
else:
    print(f"Directory does not exist: {directory}")