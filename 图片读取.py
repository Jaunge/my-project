import os#管理文件与文件夹
from loguru import logger#引入日志
import time#秒表工具包
import threading#多线程
import multiprocessing#多进程
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor#管理多线程多进程
from PIL import Image#打开对应图片细节
import glob#查找格式的图片
logger.add("image_processing.log", level="DEBUG", rotation="10 MB", compression="zip")  
logger.add(lambda msg: print(msg, end=""), level="INFO")  
''''读取图片'''
def read_photo(image_path):
    try:
        with Image.open(image_path) as img:
            '''读取单个图片信息'''
            return {
                'path':image_path,
                'size':img.size,
                'mode':img.mode,
                'format':img.format
            }
    except Exception as e:
        logger.error(f"读取图片 {image_path} 失败：{str(e)}")
        return {
            'path':image_path,#跟上文一样意思，第14行,这里未定义img
            'error':str(e)#把错误e转化为字符串
        }
def singlethreadread(image_paths):#单线程
    star_time=time.time()
    results=[]
    for i,path in enumerate(image_paths):#enumerate给每一个图片编号i
        result = read_photo(path)
        results.append(result)
        if (i+1) % 10 == 0:
            logger.info(f"已处理{i+1}/{len(image_paths)}张图片")
    end_time = time.time()
    return results,end_time-star_time#记录时间
'''多线程'''
def multiple_threadread(image_paths,max_workers=4):
    logger.info(f"开始多线程读取 (线程数: {max_workers})...")
    star_time=time.time()
    with ThreadPoolExecutor(max_workers=max_workers) as executor:#固定参数表达方式
        results=list(executor.map(read_photo,image_paths))#把任务分配在read_photo里
    end_time = time.time()
    return results,end_time-star_time#记录时间
def multiple_processread(image_paths, max_workers=4):
    print(f"开始多进程读取 (进程数: {max_workers})...")
    star_time=time.time()
    with ProcessPoolExecutor(max_workers=max_workers) as executor:#固定参数表达方式
        results=list(executor.map(read_photo,image_paths))#把任务分配在read_photo里
    end_time = time.time()
    return results,end_time-star_time#记录时间
def find_image(data_folder):#查找data里的图片文件
    if not os.path.exists(data_folder):
        print(f"error:{data_folder}don't exist")
        return[]
    image_extensions=['*.jpg','*.jpeg','*.png','*.bmp','*.gif','*.tiff','*.webp']#支持的图片的格式
    image_paths=[]
    for extension in image_extensions :
        pattern=os.path.join(data_folder,'**',extension)#os.path.join意思是把地址拼起来，‘**’是指包括data里的子文件
        image_paths.extend(glob.glob(pattern,recursive=True))#extend把找到的图片地址存放到image_paths里；glod.glod(pattern)按拼接好的地址找文件，recursive=Ture是连着子文件一起找
    return image_paths
def analyze_results(results,method_name):#分析结果，图片读取结果和使用的方式(命名)
    total_images = len(results)
    successful = sum(1 for i in results if 'error' not in i)#for~results是一个一个看结果，if是如果没有error就是成功，逻辑属于for，1指成功一次加一个1
    failed = total_images - successful
    logger.debug(f"\n{method_name} 结果分析:")
    logger.debug(f"总图片数: {total_images}")
    logger.info(f"成功读取: {successful}")
    logger.error(f"读取失败: {failed}")
    if successful > 0:
        formats = {}#空字典，记录每种格式图片片数，同一对象多种属性
        sizes = []#放置图片大小
        for result in results :
            if 'error' not in result :
                fmt = result.get('format','Unknown')
                formats[fmt]=formats.get(fmt,0) + 1#给每一种格式的图片赋值加一
                sizes.append(result['size'])
        logger.info(f'图片格式分布：{formats}')
        if sizes :
            logger.info(f"图片尺寸范围；{min(sizes)}~{max(sizes)}")
def create_test_images():#测试图片创建
    logger.debug("创建测试图片...")
    test_dir=r"二轮考核图片/二轮图片资料/data"
    os.makedirs(test_dir,exist_ok=True)
    for i in range(10):
        img=Image.new('RGB',(100,100),color=(i*25,i*25,i*25))#红绿蓝渐变
        img_path = os.path.join(test_dir,f"test_image-{i:02d}.png")
        img.save(img_path)#存放在这个地址里
    v(f"已创建10张图片到{test_dir}")
def main():
    logger.debug("=== 图片读取性能测试程序 ===\n")
    data_folder=r"二轮考核图片/二轮图片资料/data"
    logger.debug(f"正在搜索图片文件：{data_folder}")
    image_paths = find_image(data_folder)
    if not image_paths:
        logger.debug("未找到图片文件，创建测试图片...")
        create_test_images()
        image_paths = find_image(data_folder)
    if not image_paths :
        logger.cirtical("无测试图片，程序终止")
        return
    logger.info(f"找到{len(image_paths)}张图片")
    logger.debug(f"图片文件示例: {image_paths[:3]}...")#前三张地址展示
    max_test_images =1000000
    if len(image_paths) > max_test_images :
        logger.debug(f"限制测试图片数量为 {max_test_images} 张")
        image_paths = image_paths[:max_test_images]#取前限制张图片
        logger.debug(f"\n开始性能测试 (测试图片数: {len(image_paths)})...")
        logger.debug("="*60)
    #单线程测试
    results_single,time_single=singlethreadread(image_paths)
    logger.info(f"单线程耗时: {time_single:.2f} 秒")
    analyze_results(results_single, "单线程")
    logger.debug("\n" + "="*60)
    #多线程测试
    thread_workers = min(4,len(image_paths))
    results_thread,time_thread = multiple_threadread(image_paths, thread_workers)#调用函数
    logger.info(f"多线程耗时：{time_thread:.2f}秒，线程数: {thread_workers}")
    analyze_results(results_thread,"多线程")        
    #多进程
    process_workers = min(4,len(image_paths))
    results_process,time_process =multiple_processread(image_paths,process_workers)
    logger.info(f"多进程耗时：{time_process:.2f}秒，进程数: {process_workers}")
    analyze_results(results_process,"多进程") 
    # 性能对比
    logger.debug("\n" + "="*60)
    logger.debug("性能对比:")
    logger.info(f"单线程: {time_single:.2f} 秒")
    logger.info(f"多线程: {time_thread:.2f} 秒 (加速比: {time_single/time_thread:.2f}x)")
    logger.info(f"多进程: {time_process:.2f} 秒 (加速比: {time_single/time_process:.2f}x)")
    times = [time_single, time_thread, time_process]
    methods = ["单线程", "多线程", "多进程"]
    fastest_idx=times.index(min(times))#index给后面满足条件内容编号
    logger.info(f"\n最快方法: {methods[fastest_idx]}")
if __name__ == "__main__":
    main()
