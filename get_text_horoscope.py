import httpx
from bs4 import BeautifulSoup



headers = {
    "accept-language": "ru-RU,ru;q=0.9,en-US;q=0.8,en;q=0.7",
    "user-agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/140.0.0.0 Safari/537.36"
    ),
    "accept": (
        "text/html,application/xhtml+xml,application/xml;q=0.9,"
        "image/avif,image/apng,*/*;q=0.8,"
        "application/signed-exchange;v=b3;q=0.9"
    )
}


async def get_response(link: str):
    async with httpx.AsyncClient(headers=headers, follow_redirects=True) as htx:
        try:
            result: httpx.Response = await htx.get(url=link)
            if result.status_code != 200:

                import asyncio
                await asyncio.sleep(1)
                return await get_response(link=link)
            else:
                return result.content
        except Exception as e:
            print(f"Ошибка при запросе: {e}")
            return None


async def get_response(link:str):
    async with httpx.AsyncClient(headers=headers, follow_redirects=True) as htx:
        result:httpx.Response = await htx.get (url = link)
        if result.status_code !=200:
            return await get_response(link=link)
        else:
            return await result.aread()


async def get_response(link:str):
    async with httpx.AsyncClient(headers=headers, follow_redirects=True) as htx:
        result:httpx.Response = await htx.get (url = link)
        if result.status_code !=200:
            return await get_response(link=link)
        else:
            return await result.aread()


async def get_text_horoscope(zodiac: str):
    link = f"https://astroscope.ru/horoskop/ejednevniy_goroskop/{zodiac}.html"

    try:
            async with httpx.AsyncClient(headers=headers, timeout=30.0) as client:
                response = await client.get(link)

                if response.status_code == 200:
                    soup = BeautifulSoup(response.content, 'lxml')

                    # Удаляем ненужные элементы (скрипты, стили)
                    for script in soup(["script", "style", "nav", "header", "footer"]):
                        script.decompose()

                    # Ищем все возможные контейнеры с текстом
                    possible_selectors = [
                        'div.article__text',
                        'div.article__item',
                        'div.article-content',
                        'div.content',
                        'div.text',
                        'div.prediction',
                        'article div',
                        'main div',
                        '.article__text',
                        '[class*="article"]',
                        '[class*="content"]',
                        '[class*="text"]',
                        '[class*="prediction"]'
                    ]

                    text_element = None
                    for selector in possible_selectors:
                        text_element = soup.select_one(selector)
                        if text_element and len(text_element.get_text(strip=True)) > 100:
                            break

                    if not text_element:
                        # Если не нашли по селекторам, ищем любой элемент с большим количеством текста
                        all_elements = soup.find_all(['div', 'p', 'section', 'article'])
                        for element in all_elements:
                            text = element.get_text(strip=True)
                            if len(text) > 200 and not any(
                                    word in text.lower() for word in ['реклама', 'cookie', 'copyright']):
                                text_element = element
                                break

                    if text_element:
                        horoscope_text = text_element.get_text(strip=True)
                        # Обрезаем слишком длинный текст
                        if len(horoscope_text) > 4000:
                            horoscope_text = horoscope_text[:4000] + "..."

                        zodiac_names = {
                            "aries": "Овен", "taurus": "Телец", "gemini": "Близнецы",
                            "cancer": "Рак", "leo": "Лев", "virgo": "Дева",
                            "libra": "Весы", "scorpio": "Скорпион", "sagittarius": "Стрелец",
                            "capricorn": "Козерог", "aquarius": "Водолей", "pisces": "Рыбы"
                        }
                        russian_name = zodiac_names.get(zodiac, zodiac.capitalize())

                        return f"✨ {russian_name} ✨\n\n{horoscope_text}"
                    else:
                        return f"❌ Гороскоп для {zodiac} не найден"

    except Exception as e:
        return f"❌ Ошибка: {e}"




    # response_result = await get_response(link=link)
    # beautifulsoup: BeautifulSoup = BeautifulSoup(markup=response_result, features="lxml")
    # text = beautifulsoup.find(name= "div", class_= "article__text")
    # return text.text






