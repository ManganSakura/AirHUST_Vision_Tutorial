#!/usr/bin/env python3

import cv2
import numpy as np

img = cv2.imread("data/ranjinle.jpg")

height, width = img.shape[:2]
center = (width/2.0, height/2.0)

M1 = cv2.getRotationMatrix2D(center, 30, 1)
pic1 = cv2.warpAffine(img, M1, (width, height))
cv2.imwrite('pic1.jpg', pic1)

M2 = cv2.getRotationMatrix2D(center, -30, 1)
pic2 = cv2.warpAffine(pic1, M2, (width, height))
cv2.imwrite('pic2.jpg', pic2)

diff = cv2.absdiff(img, pic2)

cv2.imshow('Original', img)
cv2.imshow('Pic1 (Rotated 30)', pic1)
cv2.imshow('Pic2 (Rotated Back)', pic2)
cv2.imshow('Difference', diff)

cv2.waitKey(0)
cv2.destroyAllWindows()