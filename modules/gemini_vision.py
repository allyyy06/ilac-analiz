import os
import json
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

def analyze_image_with_gemini(image: Image.Image) -> dict:
    """
    Gemini Vision ile ilaç kutusunu analiz et.
    Yeni google.genai SDK kullanır.
    """
    try:
        from google import genai
        from google.genai import types

        client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

        prompt = """
        Bu görüntüde bir ilaç kutusu/ambalajı var.
        Lütfen şunları çıkar ve JSON formatında döndür:
        {
          "ilac_adi": "...",
          "etken_madde": "...",
          "firma": "...",
          "doz": "...",
          "form": "tablet/şurup/kapsül vb.",
          "tum_metin": "kutudaki tüm yazılar"
        }
        Sadece JSON döndür, açıklama ekleme.
        """

        # PIL Image'ı bytes'a çevir
        import io
        buf = io.BytesIO()
        image.save(buf, format="JPEG")
        image_bytes = buf.getvalue()

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=[
                types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
                prompt,
            ],
        )

        text = response.text.strip()
        if "```json" in text:
            text = text.split("```json")[1].split("```")[0].strip()
        elif "```" in text:
            text = text.split("```")[1].split("```")[0].strip()

        return json.loads(text)

    except Exception as e:
        return {"hata": str(e), "tum_metin": ""}
