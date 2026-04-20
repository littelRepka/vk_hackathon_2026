import asyncio

import httpx
import json

async def send_chunks_to_qdrant(chunks_data, base_url="http://localhost:8001"):
    url = f"{base_url}/sparse_embedding"
    #with open("response.json", "r", encoding="utf-8") as file:
       # data = json.load(file)
    async with httpx.AsyncClient(timeout=180.0) as client:  # 60 секунд вместо 5 по умолчанию
        response = await client.post(url, json=chunks_data)
        
    if response.status_code == 200:
        response_data = response.json()
        print("Chunks successfully sent to Qdrant:", response_data)
        
        # Запись response в JSON файл
        with open("response2.json", "w", encoding="utf-8") as f:
            json.dump(response_data, f, ensure_ascii=False, indent=2)
        print("Response успешно записан в response.json")
    else:
        print(f"Error sending chunks: {response.status_code}, {response.text}")

# Пример использования
chunks_payload = {
      "texts": [
      "присоединяйтесь к трансляции https://redacted.example/resource/008\nВсем привет ✌️\n14 апреля мы приглашаем всех, кому интересна Go-разработка, на митап, который пройдёт в гибридном формате (офлайн у нас в Панораме + онлайн-трансляция) в 19:00 (Мск).  \n\nДа-\nда, вы не ослышались, офлайн-митапы возвращаются!🎉 \nТак что приходите сами и отправляйте своим друзьям ссылку на регистрацию. \n\nРебята из NovaNet, Юлы и Nova Cloud поделятся своими наработками и бесценным опытом.   \n\n⭐В программе:\n\n1. Тимур Беляев, старший разработчик команды KPHP, NovaNet\nQuasigo: интерпретатор Go, используемый в ruleguard\nЗачем писать интерпретатор для Go, как он используется и соотносится с уже существующими решениями.\n\n2. Егор Власов, ведущий программист, Nova Cloud\nВоркшоп: как написат",
      "Пример текста чанка.", 
      "tps://redacted.example/resource/004 (Zoom).\n\nОфлайн увидимся в конференц-зале Севере. \n\nДекабрь у всех горит, поэтому ставьте плюсик ниже в форме, чтобы не забыть присоединиться. До встречи!\n\nhttps://redacted.example/resource/006\n​DC Backend Tech Talk | Ре\nлиз Go 1.18\n\nВсем привет! Техтолки Rocket Deli по Backend превращаются в регулярную традицию. Начинали в ноябре с одного спикера и теперь расширяем свои горизонты. Встречу посвятим релизу Go 1.18.\nПрограмма:\n📍«Generic’и в Golang — обзор и способы применения»,Роман Кедров\nВ февральском релизе Go добавляются Generic'и. Рома сделает обзор функционала и поделится несколькими способами их применения. Вместе обсудим их плюсы и минусы.\nАнтон Жаров  дополнит Рому и расскажет про Fuzzing тестирование. \n📍«Новым метод",
      "Роман"
    ]
}

async def main():
    await send_chunks_to_qdrant(chunks_payload)

asyncio.run(main())