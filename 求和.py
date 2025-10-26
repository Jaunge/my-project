import time
from loguru import logger
import threading
import multiprocessing
from concurrent.futures import ThreadPoolExecutor,ProcessPoolExecutor#管理多线程多进程
import math
logger.add("image_processing.log", level="DEBUG", rotation="10 MB", compression="zip")
logger.add(lambda msg: print(msg, end=""), level="INFO") 
def calculate_chunk(start,end):#叠加和计算方法
    result=0
    for i in range(start,end+1):
        result+=math.sqrt(i)+i*i
    return result
def single_thread_calculate(n):
    logger.debug(f"开始单线程计算")
    start_time=time.time()
    result=calculate_chunk(1,n)#调用
    end_time=time.time()
    return result,end_time-start_time
def multiple_thread_calculation(n,num_threads=4):
    logger.debug('开始多线程计算')
    start_time=time.time()
    chunk_size=n//num_threads
    chunks=[]
    for i in range(num_threads):#[0,3]
        start = i*chunk_size+1
        if i == num_threads-1:#start=4,最后一个线程，特殊情况处理
            end=n
        else:
            end=(i+1)*chunk_size
        chunks.append((start,end))
    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        futures=[executor.submit(calculate_chunk,start,end)for start,end in chunks]#executor.submit()第一个是计算方法，后面两个是执行对象
        results=[future.result() for future in futures]#记录每一个计算结果
    total_result=sum(results)#汇总
    end_time=time.time()
    return total_result,end_time-start_time
def multiple_process_calculation(n,num_process=4):#与多线程类似
    logger.debug("开始多进程计算")
    start_time=time.time()
    chunk_size=n//num_process
    chunks=[]
    for i in range (num_process):
        start = i*chunk_size+1
        if i == num_process-1:#start=4,最后一个进程
            end=n
        else:
            end=(i+1)*chunk_size
        chunks.append((start,end))
    with ProcessPoolExecutor(max_workers=num_process) as executor:
        futures=[executor.submit(calculate_chunk,start,end)for start,end in chunks]
        results=[future.result() for future in futures]
    total_result=sum(results)
    end_time=time.time()
    return total_result,end_time-start_time
def verify_calculation(n,result):#验证避免前面代码出错，不能用上面的函数，防止用错的函数检验
    logger.debug("验证计算结果")
    test_n=min(1000,n)
    expected=sum(math.sqrt(i)+i*i for i in range(1,test_n+1))
    chunk_size=n//4#计算时线程/进程为4
    actual_chunk=0
    for i in range (1,test_n+1):
        actual_chunk+=math.sqrt(i)+i*i
    logger.debug(f"验证范围: 1 到 {test_n}")
    logger.debug(f"期望结果: {expected:.2f}")
    logger.debug(f"实际结果: {actual_chunk:.2f}")
    logger.debug(f"验证通过: {abs(expected - actual_chunk) < 1e-6}")#abs是取绝对值，1e-6指小数点后6个0加1,即0.0000001
def format_number(num):#大数字格式显示
    units = [(1e12, '万亿', 1e12), (1e8, '亿', 1e8), (1e4, '万', 1e4)]#直接干列表，分别表示判断是否到某个量级，信息/操作，补充说明
    for threshold, unit, divisor in units:
        if num >= threshold:
            return f"{num / divisor:.2f}{unit}"
    return str(num)  # 都不满足时直接转字符串
def main():
    """主函数"""
    logger.debug("=== 数值计算性能测试程序 ===")
    logger.debug("计算1到N的所有整数的平方根和平方的叠加和")
    logger.info("公式: Σ(sqrt(i) + i^2) for i = 1 to N")
    # 设置计算范围
    n = 10000000  # 1千万
    logger.info(f"\n计算范围: 1 到 {format_number(n)}")
    logger.info(f"预计计算量: {format_number(n)} 次运算")
    cpu_count = multiprocessing.cpu_count()#取适配电脑cpu
    num_threads = min(8, cpu_count)
    num_processes = min(8, cpu_count)
    logger.info(f"CPU核心数: {cpu_count}")
    logger.info(f"测试线程数: {num_threads}")
    logger.info(f"测试进程数: {num_processes}")
    logger.debug("\n" + "="*60)
    result_single,time_single=single_thread_calculate(n)#单线程
    logger.info(f"单线程耗时: {time_single:.2f} 秒")
    logger.info(f"单线程结果: {result_single:.2f}")
    logger.info("\n" + "="*60)
    result_thread, time_thread = multiple_thread_calculation(n, num_threads)#多线程
    logger.info(f"多线程耗时: {time_thread:.2f} 秒 (线程数: {num_threads})")
    logger.info(f"多线程结果: {result_thread:.2f}")
    logger.debug("\n" + "="*60)
    result_process, time_process = multiple_process_calculation(n, num_processes)#多进程
    logger.info(f"多进程耗时: {time_process:.2f} 秒 (进程数: {num_processes})")
    logger.info(f"多进程结果: {result_process:.2f}")
    logger.debug("\n" + "="*60)
    logger.debug("结果验证:")
    logger.info(f"单线程结果: {result_single:.2f}")
    logger.info(f"多线程结果: {result_thread:.2f}")
    logger.info(f"多进程结果: {result_process:.2f}")
    results = [result_single, result_thread, result_process]
    max_diff = max(abs(r - results[0]) for r in results)
    logger.info(f"最大差异: {max_diff:.2e}")
    logger.info(f"结果一致: {max_diff < 1e-6}")
    logger.debug("\n" + "="*60)
    logger.debug("性能对比:")
    logger.info(f"单线程: {time_single:.2f} 秒")
    logger.info(f"多线程: {time_thread:.2f} 秒 (加速比: {time_single/time_thread:.2f}x)")
    logger.info(f"多进程: {time_process:.2f} 秒 (加速比: {time_single/time_process:.2f}x)")
    times = [time_single, time_thread, time_process]
    methods = ["单线程", "多线程", "多进程"]
    fastest_idx = times.index(min(times))
    logger.info(f"\n最快方法: {methods[fastest_idx]}")
    logger.debug("\n" + "="*60)
    logger.debug("性能分析:")
    logger.info(f"单线程效率: {n/time_single:.0f} 次运算/秒")
    logger.info(f"多线程效率: {n/time_thread:.0f} 次运算/秒")
    logger.info(f"多进程效率: {n/time_process:.0f} 次运算/秒")
    logger.debug(f"\n理论分析:")
    logger.info(f"多线程理论加速比: {num_threads}x (实际: {time_single/time_thread:.2f}x)")
    logger.info(f"多进程理论加速比: {num_processes}x (实际: {time_single/time_process:.2f}x)")
if __name__ == "__main__":
  main()