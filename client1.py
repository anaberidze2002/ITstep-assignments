import asyncio
import websockets

async def get_msg(ws):
    try:
        async for msg in ws:
            print(f"\n{msg}\n> ", end="")
    except (websockets.exceptions.ConnectionClosed, asyncio.CancelledError):
        pass

async def main():
    name = input("Enter your username: ")
    
    async with websockets.connect("ws://localhost:8765") as ws:
        await ws.send(name)
        task = asyncio.create_task(get_msg(ws))

        try:
            while True:
                text = await asyncio.to_thread(input, "> ")
                
                if text == "exit":
                    break
                
                if text.startswith("/"):
                    await ws.send(text)
                else:
                    await ws.send(f"[{name}]: {text}")
        finally:
            task.cancel()
            await task

asyncio.run(main())
