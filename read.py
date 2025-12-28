#!/usr/bin/env python3

import cv2
import numpy as np

def restore_image_from_txt(txt_path, save_path):
    with open(txt_path, 'r', encoding='utf-8') as f:
        header = f.readline().strip() 
        parts = header.split(',')
        width = int(parts[0].split('=')[1])
        height = int(parts[1].split('=')[1])
        channels = int(parts[2].split('=')[1])
        img = np.zeros((height, width, channels), dtype=np.uint8)
        content = f.read()
        content = content.replace('\n', ',') 
        pixels = [int(x) for x in content.split(',') if x.strip().isdigit()]
        pixel_array = np.array(pixels, dtype=np.uint8)
        img = pixel_array.reshape((height, width, channels))
        max_val = np.max(img)
        if max_val == 1:
            img = img * 255
    cv2.imshow("Restored Image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite(save_path, img)

restore_image_from_txt('data/pic1.txt', 'output1.png')
restore_image_from_txt('data/pic2.txt', 'output2.png')
restore_image_from_txt('data/pic3.txt', 'output3.png')