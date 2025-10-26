from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = ["SimHei", "WenQuanYi Micro Hei", "Heiti TC"]
a=Image.open('1-5.png')
im = a.convert('L')
im_array =np.array(im)
#sobel算子，对边缘强度要求高
brush_x=np.array([[-2,0,2],
                 [-4,0,4],
                 [-2,0,2]])
brush_y=np.array([[-2,-2,-4],
                 [0,0,0],
                 [2,4,2]])
height,width=im_array.shape
edge_x=np.zeros((height,width))#两个空白数组，记录上下和左右
edge_y=np.zeros((height,width))
for i in range (1,height-1):#把最外面一行去掉好定3*3的范围
    for j in range(1,width-1):
        small_area=im_array[i-1:i+2,j-1:j+2]#切片，从i-1到i+2之前
        edge_x[i,j]=np.sum(small_area*brush_x)#卷积，每个方格的矩阵权重
        edge_y[i,j]=np.sum(small_area*brush_y)
edge_all=np.sqrt(edge_x**2+edge_y**2)#拼接横竖线
max_val=np.max(edge_all)
edge_all_black=(edge_all/max_val)*255#把最亮的认为为1，其余的在0-1之间，再×255，因为黑白照片显示只有0-255
gray_array = np.array(im)
threshold = 128 
binary_array = np.where(gray_array > threshold, 255, 0).astype(np.uint8)
binary = Image.fromarray(binary_array)
plt.subplot(141)  # 左边放原图
plt.imshow(im_array, cmap='gray')  # 显示黑白原图
plt.title('灰度图')  # 标题
plt.axis('off')  # 关掉坐标轴
plt.subplot(142)  
plt.imshow(edge_all_black, cmap='gray')
plt.title('边缘检测结果')
plt.axis('off')
plt.subplot(143)  
plt.imshow(a)
plt.title('原图')
plt.axis('off')
plt.subplot(144)  
plt.imshow(binary,cmap='gray')
plt.title('二值图')
plt.axis('off')
plt.show()