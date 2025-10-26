import cv2
import numpy as np
def add_hujiao(image,a=0.02,b=0.02):
    im=np.array(image)
    height,width=im.shape[:2]#有三个维度，高，宽，3。3表示三原色
    total_pixels=height*width
    a_pixels=int(total_pixels*a)
    b_pixels=int(total_pixels*b)
    for _ in range (a_pixels):
        y=np.random.randint(0,height)
        x=np.random.randint(0,width)
        im[y,x]=255
    for _ in range (b_pixels):
        y=np.random.randint(0,height)
        x=np.random.randint(0,width)
        im[y,x]=0
    return im
if __name__ =="__main__":
    img=cv2.imread('noisy.jpg')
    if img is None:
        print(f"'img'不存在！")
    else :
        noise_1=add_hujiao(img,0.01,0.01)
        noise_2=add_hujiao(img,0.02,0.02)
        noise_3=add_hujiao(img,0.06,0.06)
        noise_1=cv2.resize(noise_1,(300,400))
        noise_2=cv2.resize(noise_2,(300,400))
        noise_3=cv2.resize(noise_3,(300,400))
        img=cv2.resize(img,(300,400))
        cv2.imshow('Original', img)
        cv2.imshow('Light Noise', noise_1)
        cv2.imshow('Medium Noise', noise_2)
        cv2.imshow('Heavy Noise', noise_3)
        cv2.imwrite('Light Noise.jpg', noise_1)
        cv2.imwrite('Medium Noise.jpg', noise_2)
        cv2.imwrite('Heavy Noise.jpg', noise_3)
        cv2.waitKey(0)
        cv2.destroyAllWindows() 
        

