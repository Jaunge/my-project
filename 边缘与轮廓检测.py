import cv2
img = cv2.imread("closing.jpg")
cv2.imshow('orange',img)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edge=cv2.Canny(img,100,200)#100~200及以上，如果只用一个阈值就会忽略小于阈值的所有值，偏差很大
contours,_=cv2.findContours(edge,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
for contour in contours:
    area = cv2.contourArea(contour)#面积
    perimeter = cv2.arcLength(contour, True)#长度
    cv2.drawContours(img, [contour], -1, (0, 255, 0), 1)#画笔，（红绿蓝的顺序）
cv2.imshow('edge',edge)
cv2.imshow('contours',img)
cv2.waitKey(0)
cv2.destroyAllWindows