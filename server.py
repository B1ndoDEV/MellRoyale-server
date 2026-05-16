import asyncio
import websockets
import os

# Храним подключенных игроков
connected = set()

async def handler(websocket):
    connected.add(websocket)
    try:
        async for message in websocket:
            # Прилетело действие от одного игрока — пересылаем его второму
            for conn in connected:
                if conn != websocket:
                    await conn.send(message)
    except websockets.ConnectionClosed:
        pass
    finally:
        connected.remove(websocket)

async def main():
    # Render сам выдает порт через переменную окружения PORT
    port = int(os.environ.get("PORT", 8080))
    async with websockets.serve(handler, "0.0.0.0", port):
        await asyncio.Future()  # запуск бесконечного цикла

if __name__ == "__main__":
    asyncio.run(main())