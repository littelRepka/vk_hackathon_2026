import asyncio

import httpx
import json

async def send_chunks_to_qdrant( base_url="http://localhost:8001"):
    url = f"{base_url}/index"
   # file = open("C:/Users/ivank/Desktop/Хахатон/it-academy-hackathon-solution-example/data/Go Nova.json")
    with open("C:/Users/ivank/Desktop/Хахатон/it-academy-hackathon-solution-example/data/Go Nova.json", "r", encoding="utf-8") as file:
        data = json.load(file)
    async with httpx.AsyncClient() as client:
        
        response = await client.post(url, json=data)
        
    if response.status_code == 200:
        response_data = response.json()
        print("Chunks successfully sent to Qdrant:", response_data)
        
        # Запись response в JSON файл
        with open("response3.json", "w", encoding="utf-8") as f:
            json.dump(response_data, f, ensure_ascii=False, indent=2)
        print("Response успешно записан в response.json")

    else:
        print(f"Error sending chunks: {response.status_code}, {response.text}")
        

# Пример использования

async def main():
    await send_chunks_to_qdrant()

asyncio.run(main())