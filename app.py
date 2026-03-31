import os, io, base64
from flask import Flask, render_template, request, send_file, jsonify
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

# Shrift yo'li
FONT_BOLD = "static/fonts/Montserrat-Bold.ttf"

def create_card_logic(data):
    # Katta o'lcham (4K sifat uchun)
    w, h = 2100, 1200 
    style = data.get('card_style', 'gold')
    
    # Ranglar
    accent = "#c5a059" if style == 'gold' else "#E5E4E2"
    if style == 'carbon': accent = "#FF3131"

    img = Image.new('RGB', (w, h), color='#050505')
    draw = ImageDraw.Draw(img)
    
    # 4 ta burchakda naqshlar (Siz aytgan talab)
    length = 150
    thick = 8
    # Top-Left, Top-Right, Bottom-Left, Bottom-Right
    corners = [
        [(50, 50), (50+length, 50), (50, 50+length)],
        [(w-50, 50), (w-50-length, 50), (w-50, 50+length)],
        [(50, h-50), (50+length, h-50), (50, h-50-length)],
        [(w-50, h-50), (w-50-length, h-50), (w-50, h-50-length)]
    ]
    for c in corners:
        draw.line([c[0], c[1]], fill=accent, width=thick)
        draw.line([c[0], c[2]], fill=accent, width=thick)

    try:
        f_name = ImageFont.truetype(FONT_BOLD, 120)
        f_job = ImageFont.truetype(FONT_BOLD, 45)
    except:
        f_name = f_job = ImageFont.load_default()

    # Matnlarni yozish
    name = " ".join(list(data.get('name', 'ISM SHARIF').upper()))
    draw.text((w//2, h//2 - 100), name, fill=accent, font=f_name, anchor="mm")
    
    job = data.get('job', 'CHIEF EXECUTIVE').upper()
    draw.text((w//2, h//2 + 50), job, fill="#888", font=f_job, anchor="mm")
    
    return img

@app.route('/')
def index(): return render_template('index.html')

@app.route('/api/preview', methods=['POST'])
def preview():
    img = create_card_logic(request.form)
    # Preview uchun rasmni kichraytiramiz (tez yuklanishi uchun)
    img.thumbnail((800, 450))
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    return jsonify({'image': base64.b64encode(buf.getvalue()).decode('utf-8')})

@app.route('/download', methods=['POST'])
def download():
    img = create_card_logic(request.form)
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    buf.seek(0)
    return send_file(buf, mimetype='image/png', as_attachment=True, download_name="Elite_Card_HQ.png")

if __name__ == '__main__':
    app.run(debug=True, port=8000)