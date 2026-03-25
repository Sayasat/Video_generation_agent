import requests
import time
from typing import List

# Ваш API ключ от AIML или Veo
aimlapi_key = "AIzaSyCVWbD1-01wgiDSWPvLwEyE9sBGCWWuHYA"
base_url = "https://api.aimlapi.com/v2"

# Модель слайда
class Slide:
    def __init__(self, slide_number, title, content_layout, text_content, learning_insight, visual_description, need_vis_video):
        self.slide_number = slide_number
        self.title = title
        self.content_layout = content_layout
        self.text_content = text_content
        self.learning_insight = learning_insight
        self.visual_description = visual_description
        self.need_vis_video = need_vis_video
        self.video_url = None  # Видео будет добавлено после генерации

# Генерация видео с помощью API
def generate_video(visual_description: str):
    url = f"{base_url}/video/generations"
    headers = {
        "Authorization": f"Bearer {aimlapi_key}", 
    }

    data = {
        "model": "google/veo-3.1-t2v",
        "prompt": visual_description,
    }

    response = requests.post(url, json=data, headers=headers)

    if response.status_code >= 400:
        print(f"Error: {response.status_code} - {response.text}")
        return None
    else:
        response_data = response.json()
        return response_data.get("id")  # Возвращаем generation_id для отслеживания

# Получение видео по generation_id
def get_video(gen_id):
    url = f"{base_url}/video/generations"
    params = {
        "generation_id": gen_id,
    }

    headers = {
        "Authorization": f"Bearer {aimlapi_key}", 
    }

    response = requests.get(url, params=params, headers=headers)
    if response.status_code == 200:
        return response.json()
    return None

# Основная функция для генерации слайдов с видео
def generate_slide_with_video(slide: Slide):
    # Если нужно видео для слайда, генерируем видео
    if slide.need_vis_video:
        print(f"Generating video for slide {slide.slide_number}...")
        gen_id = generate_video(slide.visual_description)
        if gen_id:
            print(f"Generation ID: {gen_id}")
            # Пытаемся получить видео, если оно готово
            start_time = time.time()
            timeout = 1000  # Максимальное время ожидания 1000 секунд
            while time.time() - start_time < timeout:
                video_response = get_video(gen_id)
                if video_response:
                    status = video_response.get("status")
                    print(f"Status: {status}")

                    if status in ["waiting", "active", "queued", "generating"]:
                        print("Still waiting... Checking again in 10 seconds.")
                        time.sleep(10)
                    else:
                        video_url = video_response.get("video_url")
                        print(f"Video ready: {video_url}")
                        slide.video_url = video_url
                        return slide  # Возвращаем слайд с видео
                else:
                    print("Error: No response from API")
                    break
        else:
            print(f"Error generating video for slide {slide.slide_number}")
    
    # Если видео не нужно, возвращаем слайд без видео
    return slide

# Пример слайда
slide1 = Slide(
    slide_number=1,
    title="Introduction to AI",
    content_layout="Title and Text",
    text_content=["Artificial Intelligence is the simulation of human intelligence in machines."],
    learning_insight="Understanding AI is crucial for modern applications.",
    visual_description="A robot interacting with a human in an office environment",
    need_vis_video=True
)

# Генерация слайда с видео
slide_with_video = generate_slide_with_video(slide1)

# Печать информации о слайде и видео
if slide_with_video.video_url:
    print(f"Slide {slide_with_video.slide_number} Video URL: {slide_with_video.video_url}")
else:
    print(f"Slide {slide_with_video.slide_number} has no video.")