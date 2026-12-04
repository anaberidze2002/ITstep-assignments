import asyncio
import websockets

clients = {}

async def send_all(text, sender=None):
    for ws in list(clients):
        if ws != sender:
            try:
                await ws.send(text)
            except websockets.exceptions.ConnectionClosed:
                pass

async def handler(ws):
    name = ""
    try:
        async for msg in ws:
            if not name:
                name = msg
                clients[ws] = name
                await send_all(f"{name} joined the chat", ws)
            elif msg.startswith("/echo "):
                word = msg[6:]
                await ws.send(word.upper())
            elif msg == "/users":
                users = ", ".join(clients.values())
                await ws.send(f"Online: {users}")
            else:
                await send_all(msg)

    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        if ws in clients:
            clients.pop(ws)
            await send_all(f"{name} left the chat")

async def main():
    async with websockets.serve(handler, "localhost", 8765):
        print("Server started...")
        await asyncio.Future()

asyncio.run(main())
