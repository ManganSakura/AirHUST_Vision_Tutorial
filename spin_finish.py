#!/usr/bin/env python3
import cv2
import numpy as np
import math

img = cv2.imread("data/ranjinle.jpg")
h, w = img.shape[:2]
center = (w // 2, h // 2)

# --- 第一步：旋转 30 度（带画布扩展）---
angle = 30
M1 = cv2.getRotationMatrix2D(center, angle, 1.0)

# 1. 计算旋转后的新画布宽高 (根据三角函数)
# abs_cos = |cos(theta)|, abs_sin = |sin(theta)|
cos = np.abs(M1[0, 0])
sin = np.abs(M1[0, 1])

new_w = int((h * sin) + (w * cos))
new_h = int((h * cos) + (w * sin))

# 2. 【关键】修正旋转矩阵的平移量
# 因为画布变大了，旧的中心点 (w/2, h/2) 不再是新画布的中心
# 我们需要把图像“挪”到新画布的正中央
M1[0, 2] += (new_w / 2) - center[0]
M1[1, 2] += (new_h / 2) - center[1]

# 3. 使用新尺寸进行变换，这样四个角就不会被切掉了
pic1 = cv2.warpAffine(img, M1, (new_w, new_h))
cv2.imwrite('pic1_expanded.jpg', pic1)

# --- 第二步：转回来 -30 度 ---
# 此时 pic1 是变大了的图，我们把它转回去
# 注意：如果要完美还原回原图大小，这里需要逆向操作（裁剪），
# 但为了演示原理，我们简单地只做旋转，可能会保留黑边。
h_new, w_new = pic1.shape[:2]
center_new = (w_new // 2, h_new // 2)

M2 = cv2.getRotationMatrix2D(center_new, -angle, 1.0)

# 计算转回来后的尺寸 (理论上应该接近原图尺寸，但会带有额外的黑边区域)
# 如果你想直接切回原图大小，可以直接用:
# M2[0, 2] += (w / 2) - center_new[0]
# M2[1, 2] += (h / 2) - center_new[1]
# pic2 = cv2.warpAffine(pic1, M2, (w, h))

# 这里演示保持完整性：
pic2 = cv2.warpAffine(pic1, M2, (w_new, h_new))
cv2.imwrite('pic2_restored.jpg', pic2)

# --- 展示 ---
cv2.imshow('Pic1 (Expanded)', pic1)
cv2.imshow('Pic2 (Restored)', pic2)
cv2.waitKey(0)
cv2.destroyAllWindows()