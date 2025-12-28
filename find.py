#!/usr/bin/env python3
import cv2
import numpy as np

def find_color_anomaly_rect(channel_plus, channel_minus, color_name):
    """
    通过通道相减寻找异常区域
    :param channel_plus: 应该是被异常增强的通道 (如 Green)
    :param channel_minus: 应该是被异常抑制的通道 (如 Red)
    :param color_name: 用于显示的名称
    """
    # 1. 通道相减 (注意：必须用 cv2.subtract，它会处理负数截断为0)
    # 逻辑：如果某像素 (G - R) > 50，说明它绿得不正常
    diff = cv2.subtract(channel_plus, channel_minus)
    
    # 2. 二值化 (Threshold)
    # 只要差值大于 50 (经验值)，就认为是异常点
    _, mask = cv2.threshold(diff, 50, 255, cv2.THRESH_BINARY)
    
    # 3. 形态学操作 (关键步骤！)
    # 作用：把“零散”的像素点“粘”在一起，填补内部空洞，消除噪点
    kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (15, 15))
    mask_clean = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
    mask_clean = cv2.morphologyEx(mask_clean, cv2.MORPH_OPEN, kernel)
    
    # 4. 寻找最大轮廓
    contours, _ = cv2.findContours(mask_clean, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    if contours:
        # 找到面积最大的轮廓（也就是那个色块）
        c = max(contours, key=cv2.contourArea)
        x, y, w, h = cv2.boundingRect(c)
        return (x, y, w, h), mask_clean
    return None, mask_clean

# --- 主程序 ---
img = cv2.imread("data/processed_lena.jpg")
vis_img = img.copy()

# 1. 分离通道
b, g, r = cv2.split(img)

# 2. 寻找【绿色异常块】 (Green 强，Red 弱)
# 计算 G - R
green_rect, green_mask = find_color_anomaly_rect(g, r, "Green Block")

if green_rect:
    x, y, w, h = green_rect
    print(f"找到绿色异常块: x={x}, y={y}, w={w}, h={h}")
    print(f"--> 代码建议: roi = img[{y}:{y+h}, {x}:{x+w}]")
    cv2.rectangle(vis_img, (x, y), (x+w, y+h), (0, 255, 0), 2)
    cv2.putText(vis_img, "Green Anomaly", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

# 3. 寻找【蓝色异常块】 (Blue 强，Red 弱)
# 计算 B - R
blue_rect, blue_mask = find_color_anomaly_rect(b, r, "Blue Block")

if blue_rect:
    x, y, w, h = blue_rect
    print(f"找到蓝色异常块: x={x}, y={y}, w={w}, h={h}")
    print(f"--> 代码建议: roi = img[{y}:{y+h}, {x}:{x+w}]")
    cv2.rectangle(vis_img, (x, y), (x+w, y+h), (255, 0, 0), 2)
    cv2.putText(vis_img, "Blue Anomaly", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)

# --- 展示结果 ---
# 为了让你看懂原理，我展示了生成的 Mask
cv2.imshow("1. Green - Red Mask", green_mask)
cv2.imshow("2. Blue - Red Mask", blue_mask)
cv2.imshow("3. Final Detection", vis_img)

cv2.waitKey(0)
cv2.destroyAllWindows()