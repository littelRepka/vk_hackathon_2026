import asyncio

import httpx
import json

async def send_chunks_to_qdrant(chunks_data, base_url="http://localhost:8002"):
    url = f"{base_url}/insert_chunks"
    with open("response3.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    async with httpx.AsyncClient(timeout=180.0) as client:  # 60 секунд вместо 5 по умолчанию
        response = await client.post(url, json=data)
        
    if response.status_code == 200:
        print("Chunks successfully sent to Qdrant:", response.json())
    else:
        print(f"Error sending chunks: {response.status_code}, {response.text}")

# Пример использования
chunks_payload = {
  "chunks": [
    {
      "page_content": "Пример текста чанка.",
      "dense_content": "Пример текста чанка.",
      "sparse_content": "Пример текста чанка.",
      "message_ids": ["msg001"]
    }
  ],
  "chat_metadata": {
    "chat_name": "Тестовый Чат",
    "chat_type": "group",
    "chat_id": "chat001",
    "chat_sn": "sn001",
    "thread_sn": None
  }
}

async def main():
    await send_chunks_to_qdrant(chunks_payload)

asyncio.run(main())