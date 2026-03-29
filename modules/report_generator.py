from fpdf import FPDF
import io
import os
from datetime import datetime

# Windows'ta font yolları
FONT_PATHS = {
    "regular": os.path.join(os.path.dirname(__file__), "..", "assets", "fonts", "DejaVuSans.ttf"),
    "bold":    os.path.join(os.path.dirname(__file__), "..", "assets", "fonts", "DejaVuSans-Bold.ttf"),
}

def generate_pdf_report(drug_name: str, analysis_text: str) -> bytes:
    """
    Analiz sonucunu PDF olarak oluştur ve bytes döndür.
    Türkçe karakter desteği için DejaVu fontları kullanır.
    """
    pdf = FPDF()
    pdf.add_page()

    # Font yolları kontrolü
    regular_path = os.path.abspath(FONT_PATHS["regular"])
    bold_path    = os.path.abspath(FONT_PATHS["bold"])

    try:
        pdf.add_font("DejaVu", "",  regular_path, uni=True)
        pdf.add_font("DejaVu", "B", bold_path,    uni=True)
        font_name = "DejaVu"
    except Exception:
        # Fallback: Arial (Türkçe desteği sınırlı ama crash olmaz)
        font_name = "Arial"

    # Başlık
    pdf.set_font(font_name, "B", 16)
    pdf.cell(0, 12, f"Ilac Analiz Raporu: {drug_name}", ln=True, align="C")
    pdf.set_font(font_name, "", 10)
    pdf.cell(0, 8, f"Olusturulma: {datetime.now().strftime('%d.%m.%Y %H:%M')}", ln=True, align="C")
    pdf.ln(5)

    # Uyarı kutusu
    pdf.set_fill_color(255, 243, 205)
    pdf.set_font(font_name, "B", 10)
    pdf.multi_cell(
        0, 8,
        "UYARI: BU RAPOR BILGILENDIRME AMAÇLIDIR. TIBBI TAVSIYE DEGILDIR. "
        "ILAC KULLANMADAN ONCE DOKTORUNUZA DANISSINIZ.",
        fill=True
    )
    pdf.ln(5)

    # Analiz içeriği — markdown işaretlerini temizle
    pdf.set_font(font_name, "", 11)
    clean_text = (
        analysis_text
        .replace("##", "")
        .replace("**", "")
        .replace("*", "")
        .replace("⚠️", "[!]")
        .replace("💊", "[D]")
        .replace("🎯", "[>]")
        .replace("⚗️", "[~]")
        .replace("🚫", "[X]")
        .replace("🔄", "[<>]")
        .replace("💡", "[i]")
        .replace("🏥", "[+]")
    )
    pdf.multi_cell(0, 7, clean_text)

    pdf_output = pdf.output(dest="S")
    if isinstance(pdf_output, str):
        return pdf_output.encode("latin-1")
    return bytes(pdf_output)
