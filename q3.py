import cv2
import numpy as np
import time
print(cv2.__version__)
raw_video=cv2.VideoCapture("video.mp4")
time.sleep(1)
img = cv2.imread("image1.jpg")
img2 = cv2.imread("image2.jpg")
img2 = cv2.resize(img2, (img.shape[1], img.shape[0]))
hsv2 = cv2.cvtColor(img2, cv2.COLOR_BGR2HSV)
lower_green = np.array([40,100,100])
upper_green = np.array([80,255,255])
green_mask = cv2.inRange(hsv2, lower_green, upper_green)
green_mask = cv2.morphologyEx(green_mask, cv2.MORPH_OPEN, np.ones((3,3), np.uint8), iterations = 2)
green_mask = cv2.dilate(green_mask, np.ones((3,3), np.uint8), iterations = 1)
mask_non_green = cv2.bitwise_not(green_mask)
final_output = img.copy()
final_output = img2[mask_non_green == 255]
cv2.imshow("Mask", final_output)
cv2.waitKey(0)
cv2.destroyAllWindows()