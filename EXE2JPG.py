# -*- coding: utf-8 -*-
# @Time : 2023/10/8 17:14
# @Author : jiexu
# @File : e.py


import os
import sys  # 添加 sys 模块以获取程序本身的名称

# 显示作者信息
print("-"*26)
print("Author: macparno@gmail.com")
print("2023/04/01")
print("-"*26)

# 获取当前程序的名称并转换为小写
current_program_name = os.path.basename(sys.argv[0]).lower()

# 遍历当前文件夹中的所有 .exe 文件
for file_name in os.listdir('.'):
    if file_name.lower().endswith('.exe') and file_name.lower() not in [current_program_name, 'upx.exe']:
        # 创建以 .exe 文件名命名的新文件夹
        folder_name = os.path.splitext(file_name)[0]
        os.makedirs(folder_name, exist_ok=True)
        
        with open(file_name, 'rb') as f:
            data = f.read()
            
            # 支持 JPEG 格式
            start_indices = [i for i in range(len(data)) if data.startswith(b'\xFF\xD8\xFF', i)]
            for idx, start_idx in enumerate(start_indices):
                # 自动确认 JPEG 图像大小
                end_idx = data.find(b'\xFF\xD9', start_idx) + 2  # 找到 JPEG 文件结束标志
                if end_idx > start_idx and end_idx <= len(data):
                    output_file = os.path.join(folder_name, f'{idx:03}.jpg')
                    with open(output_file, 'wb') as img:
                        print(f"Saving image: {output_file}...")
                        img.write(data[start_idx:end_idx])
                # else:
                    # print(f"Skipping invalid JPG at index {start_idx}: invalid end marker or exceeds data length.")

            # 支持 BMP 格式
            start_indices = [i for i in range(len(data)) if data.startswith(b'\x42\x4D', i)]
            for idx, start_idx in enumerate(start_indices):
                # 确保文件头完整
                if start_idx + 6 <= len(data):
                    file_size = int.from_bytes(data[start_idx + 2:start_idx + 6], byteorder='little')
                    end_idx = start_idx + file_size

                    # 验证文件大小是否合理
                    if file_size > 0 and end_idx <= len(data):
                        # 进一步验证 BMP 文件头的其他字段（如宽度和高度）
                        width = int.from_bytes(data[start_idx + 18:start_idx + 22], byteorder='little')
                        height = int.from_bytes(data[start_idx + 22:start_idx + 26], byteorder='little')
                        if width > 0 and height > 0:
                            output_file = os.path.join(folder_name, f'{idx:03}.bmp')
                            with open(output_file, 'wb') as img:
                                print(f"Saving image: {output_file}...")
                                img.write(data[start_idx:end_idx])
                        # else:
                            # print(f"Skipping invalid BMP at index {start_idx}: invalid width ({width}) or height ({height}).")
                    # else:
                        # print(f"Skipping invalid BMP at index {start_idx}: size {file_size} is invalid or exceeds data length.")
                # else:
                    # print(f"Skipping invalid BMP at index {start_idx}: incomplete header.")

            # 支持 PNG 格式
            start_indices = [i for i in range(len(data)) if data.startswith(b'\x89\x50\x4E\x47', i)]
            for idx, start_idx in enumerate(start_indices):
                # PNG 文件结束标志为 IEND (49 45 4E 44) 后跟 4 字节校验码
                end_idx = data.find(b'\x49\x45\x4E\x44', start_idx) + 8  # 找到 PNG 文件结束标志
                if end_idx > start_idx:
                    output_file = os.path.join(folder_name, f'{idx:03}.png')
                    with open(output_file, 'wb') as img:
                        print(f"Saving image: {output_file}...")
                        img.write(data[start_idx:end_idx])

print("-"*26)
print("Author: macparno@gmail.com")
print("2023/04/01")
print("-"*26)
print("OK!")
input("Press Enter to exit...")  # 添加此行以防止窗口自动关闭