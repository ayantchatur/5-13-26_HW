import cv2
import numpy as np
import time
print(cv2.__version__)
raw_video=cv2.VideoCapture("video.mp4")
time.sleep(1)
count = 0
background = 0
for i in range(60):
    return_val, background = raw_video.read()
    print(background)
    if return_val == False:
        continue
background = np.flip(background, axis = 1)
while(raw_video.isOpened()):
    return_val, img = raw_video.read()
    if not return_val:
        break
    count += 1
    img = np.flip(img, axis = 1)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    lower_red = np.array([100,40,40])
    upper_red = np.array([100,255,255])
    mask1=cv2.inRange(hsv,lower_red,upper_red)
    lower_red = np.array([155,40,40])
    upper_red = np.array([180,255,255])
    mask2 = cv2.inRange(hsv,lower_red,upper_red)
    mask1 = mask1 + mask2
    mask1=cv2.morphologyEx(mask1,cv2.MORPH_OPEN,np.ones((3,3), np.uint8),iterations = 2)
    mask1=cv2.dilate(mask1,np.ones((3,3), np.uint8), iterations =1)
    lower_blue1 = np.array([94,80,2])
    upper_blue1 = np.array([126,255,255])
    mask_a = cv2.inRange(hsv, lower_blue1, upper_blue1)
    lower_blue2 = np.array([90,50,50])
    upper_blue2 = np.array([110,255,255])
    mask_b = cv2.inRange(hsv, lower_blue2, upper_blue2)
    mask3 = mask_a + mask_b
    mask4 = mask1+mask3
    mask4=cv2.morphologyEx(mask4,cv2.MORPH_OPEN,np.ones((3,3), np.uint8),iterations = 2)
    mask4=cv2.dilate(mask4,np.ones((3,3), np.uint8), iterations =1)
    mask2=cv2.bitwise_not(mask4)
    res1=cv2.bitwise_and(background,background, mask=mask4)
    res2=cv2.bitwise_and(img,img,mask = mask2)
    final_output = cv2.addWeighted(res1, 1, res2, 1 , 0)
    cv2.imshow("Invisible Man", final_output)
    k=cv2.waitKey(10)
    if k == 27:
        break