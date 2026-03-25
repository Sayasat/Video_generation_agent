import os
from slide_agent import get_slide_agent

def main():
    API_KEY = "AIzaSyCMR_Abx5PZE41thVX2WSSIHkGJvarjmSY" 
    
    agent = get_slide_agent(API_KEY)

    raw_text = """
    Принцип работы лидара (LiDAR) в робототехнике. 
    Лидар испускает лазерные лучи, которые отражаются от объектов. 
    Измеряя время возврата луча, система строит 3D-облако точек.
    """
    
    print("🚀 Этап 1: Структурирование контента...")
    result = agent(raw_text)

    presentation = result.content

    # ПРОВЕРКА: Если вдруг .content это все еще не объект, а строка JSON
    import json
    if isinstance(presentation, str):
        from schemas import Presentation
        presentation = Presentation.model_validate_json(presentation)
    
    print(f"\nТема: {presentation.topic}")
    print("-" * 50)

    for slide in presentation.slides:
        print(f"\n[Слайд {slide.slide_number}] {slide.title_slide}")
        print(f"💡 Insight: {slide.learning_insight}")
        
        if slide.need_vis_video:
            print(f"📽️ СТАТУС: Требуется генерация видео.")
            print(f"🎬 Отправка запроса в Veo с промптом: '{slide.visual_description}'")
            # Здесь вызывается логика: video = veo_model.generate(slide.visual_description)
        else:
            print(f"🖼️ СТАТУС: Видео не требуется. Используем статичный макет.")

if __name__ == "__main__":
    main()