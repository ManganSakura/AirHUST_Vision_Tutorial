#!/usr/bin/env python3
import cv2
import os

img = cv2.imread("data/hesiqi.png")
cv2.imshow("Image", img)
output_dir = "output"
os.makedirs(output_dir, exist_ok=True) 
    
cv2.imwrite(os.path.join(output_dir, "original.jpg"), img)
cv2.waitKey(0)