import cv2
img = cv2.imread('e&d.png', cv2.IMREAD_GRAYSCALE)#腐蚀与膨胀是针对灰度的
keral=(3,3)
img_f=cv2.erode(img,keral)
img_p=cv2.dilate(img,keral)
img_open=cv2.erode(img_p,keral)
img_close=cv2.dilate(img_f,keral)
img=cv2.resize(img,(300,400))
img_f=cv2.resize(img_f,(300,400))
img_p=cv2.resize(img_p,(300,400))
img_open=cv2.resize(img_open,(300,400))
img_close=cv2.resize(img_close,(300,400))
cv2.imshow('orainge',img)
cv2.imshow('erode',img_f)
cv2.imshow('dilate',img_p)
cv2.imshow('open',img_open)
cv2.imshow('close',img_close)
cv2.waitKey(0)
cv2.destroyAllWindows
