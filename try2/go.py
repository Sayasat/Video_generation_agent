import json
from typing import List
from pydantic import BaseModel
from strands import Agent
from strands.models.gemini import GeminiModel
from pptx import Presentation as PptxGen
from pptx.util import Inches
from google import genai

# --- Схема ---
class Slide(BaseModel):
    slide_number: int
    title_slide: str
    content_layout: str
    text_content_slide: List[str]
    learning_insight: str
    visual_description: str
    need_vis_video: bool

class Presentation(BaseModel):
    topic: str
    slides: List[Slide]

# --- Инициализация ---
API_KEY = "AIzaSyCVWbD1-01wgiDSWPvLwEyE9sBGCWWuHYA"
client = genai.Client(api_key=API_KEY)
model = GeminiModel(client_args={"api_key": API_KEY}, model_id="gemini-2.5-pro", params={"temperature": 0.4, "max_output_tokens": 4096, "top_p": 0.9, "top_k": 40})
agent = Agent(model=model, system_prompt="AI Slide Creator", structured_output_model=Presentation)

def main():
    raw_text = "Принцип работы LiDAR: излучение импульсов, отражение, расчет расстояния, построение 3D-карты."
    
    print("🧠 Структурирование...")
    result = agent(raw_text)
    presentation = result.structured_output
    
    # Создаем презентацию
    prs = PptxGen()
    for s in presentation.slides:
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = s.title_slide
        slide.placeholders[1].text = "\n".join(s.text_content_slide)
    pptx_path = "LiDAR_Lecture.pptx"
    prs.save(pptx_path)

    for s in presentation.slides:
        print(f"--- [Слайд {s.slide_number}] {s.title_slide} ---")
        if s.need_vis_video:
            print("🎬 Генерация видео...")
            op = client.models.generate_videos(
                model='veo-3.1-fast-generate-preview',
                prompt=f"{s.visual_description}. Cinematic 3D animation."
            )
            
            # ФИКС ОШИБКИ: Убираем скобки у .result
            video_results = op.result 
            
            if video_results:
                vid = video_results[0]
                fname = f"slide_{s.slide_number}.mp4"
                vid.video.save(fname)
                print(f"✅ Сохранено: {fname}")
                
                # Вставка в PPTX
                prs = PptxGen(pptx_path)
                curr_s = prs.slides[s.slide_number - 1]
                movie = curr_s.shapes.add_movie(
                    fname, 
                    left=Inches(0.5), 
                    top=Inches(1.5), 
                    width=Inches(9), 
                    height=Inches(5),
                    poster_frame_image=None, # Можно добавить скриншот видео позже
                    mime_type='video/mp4'
                )
                prs.save(pptx_path)
        else:
            print("🖼️ Статика.")

    print("\n📁 Готово!")

if __name__ == "__main__":
    main()