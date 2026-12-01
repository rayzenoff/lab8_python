import asyncio
import time


async def process_task(name, delay):
    print(f"{name}: начало выполнения")

    await asyncio.sleep(delay)

    print(f"{name}: выполнение завершено")
    return name


async def main():
    start_time = time.perf_counter()

    tasks = [
        asyncio.create_task(process_task("Задача 1", 1)),
        asyncio.create_task(process_task("Задача 2", 2)),
        asyncio.create_task(process_task("Задача 3", 3)),
    ]

    results = await asyncio.gather(*tasks)

    elapsed_time = time.perf_counter() - start_time

    print(f"\nЗавершены: {', '.join(results)}")
    print(f"Общее время: {elapsed_time:.2f} сек.")


if __name__ == "__main__":
    asyncio.run(main())