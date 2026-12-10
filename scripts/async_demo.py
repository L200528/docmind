import time
import asyncio

# ----------------- 同步执行区 -----------------
def fetch_data(name):
    print(f"开始处理 {name}...")
    time.sleep(1)  # 傻等 1 秒
    print(f"完成 {name}！")

def run_sync():
    start_time = time.time()
    print("--- 开始同步（串行）执行 ---")
    
    fetch_data("任务 A")
    fetch_data("任务 B")
    fetch_data("任务 C")
    
    end_time = time.time()
    print(f"同步总耗时: {end_time - start_time:.2f} 秒\n")


# ----------------- 异步执行区 -----------------
async def fetch_data_async(name):
    print(f"开始处理 {name}...")
    await asyncio.sleep(1)  # 遇到等待，交出控制权
    print(f"完成 {name}！")

async def run_async():
    start_time = time.time()
    print("--- 开始异步（并发）执行 ---")
    
    await asyncio.gather(
        fetch_data_async("任务 A"),
        fetch_data_async("任务 B"),
        fetch_data_async("任务 C")
    )
    
    end_time = time.time()
    print(f"异步总耗时: {end_time - start_time:.2f} 秒\n")


# ----------------- 入口 -----------------
if __name__ == "__main__":
    run_sync()
    asyncio.run(run_async())