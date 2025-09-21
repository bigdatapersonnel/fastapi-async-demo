import asyncio

# 模拟一个耗时的异步处理函数
async def process_data_async(text: str) -> str:
    await asyncio.sleep(2)  # 模拟耗时操作（2秒）
    return text.upper()  # 模拟"处理结果"：转成大写