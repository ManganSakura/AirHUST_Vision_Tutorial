#!/usr/bin/env python3
import cv2
import os
import numpy as np


# 1. 读取图像
img = cv2.imread("data/processed_lena.jpg")

# 复制一份用于修复，避免修改原变量
fixed_img = img.copy()

# ==========================================
# 区域 1：上方矩形 (看起来是绿的，应该是红的)
# ==========================================
# 估计坐标 (请根据你的截图上的标尺微调)
y1, y2 = 50, 301
x1, x2 = 100, 551

# 提取该区域 (引用)
roi_top = fixed_img[y1:y2, x1:x2]

fixed_img[y1:y2, x1:x2] = roi_top[:, :, [2, 0, 1]]

print("已修复上方区域：通道重排 ")

# ==========================================
# 区域 2：左下矩形 (看起来是蓝的，应该是紫/红的)
# ==========================================
# 估计坐标
# y: 大概从 250 到 500 (到底部)
# x: 大概从 30 到 200
y3, y4 = 300, 640
x3, x4 = 50, 200

# 提取该区域
roi_bottom = fixed_img[y3:y4, x3:x4]

# 核心操作：交换 B 和 R 通道
# 原始顺序 B-G-R (0, 1, 2)
# 我们把它变成 R-G-B (2, 1, 0)
fixed_img[y3:y4, x3:x4] = roi_bottom[:, :, [2, 1, 0]]

print("已修复左下区域")

# ==========================================
# 展示结果
# ==========================================
cv2.imshow("Original Broken", img)
cv2.imshow("Fixed Lena", fixed_img)

cv2.waitKey(0)
cv2.destroyAllWindows()

# 保存结果
cv2.imwrite("fixed_lena.png", fixed_img)