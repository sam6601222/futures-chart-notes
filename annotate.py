from PIL import Image, ImageDraw, ImageFont
import os

def annotate_futures():
    img_path = r'c:\Users\USER\Desktop\AI\futures_notes\market_snapshot.png'
    output_path = r'c:\Users\USER\Desktop\AI\futures_notes\market_annotated_v2.png'
    
    if not os.path.exists(img_path):
        print(f"File not found: {img_path}")
        return

    # Load image
    img = Image.open(img_path).convert("RGB")
    draw = ImageDraw.Draw(img)
    
    # Fonts
    try:
        font_path = "C:\\Windows\\Fonts\\msjh.ttc" # Microsoft JhengHei
        font_s = ImageFont.truetype(font_path, 15)
        font_m = ImageFont.truetype(font_path, 19)
        font_l = ImageFont.truetype(font_path, 22)
    except:
        font_s = ImageFont.load_default()
        font_m = ImageFont.load_default()
        font_l = ImageFont.load_default()

    # Colors
    PURPLE = (188, 140, 242) # Buy / Short Cover
    CYAN = (0, 255, 255)     # Sell / Long Cover
    WHITE = (255, 255, 255)
    GRAY = (200, 200, 200)

    def draw_tag(x, y, text, color, position="top"):
        """Draws a pointer and text box away from K-bars."""
        # Significant pointer length to move text out of K-bar zone
        pointer_len = 80 if position == "top" else 100
        
        if position == "top":
            # Pointer points down to the candle from above
            # Start from top edge of chart (approx y=50)
            target_y = y
            start_y = 60 
            draw.line([(x, target_y), (x, start_y)], fill=color, width=2)
            draw.polygon([(x-8, target_y-10), (x+8, target_y-10), (x, target_y)], fill=color)
            txt_y = start_y - 20
        else:
            # Pointer points up to the candle from below
            # Move to bottom zone (approx y=550)
            target_y = y
            start_y = 540
            draw.line([(x, target_y), (x, start_y)], fill=color, width=2)
            draw.polygon([(x-8, target_y+10), (x+8, target_y+10), (x, target_y)], fill=color)
            txt_y = start_y + 10

        # Text background
        bbox = draw.multiline_textbbox((x, txt_y), text, font=font_s, align="center")
        w = bbox[2] - bbox[0]
        h = bbox[3] - bbox[1]
        t_left = x - w // 2 - 5
        t_top = txt_y if position == "bottom" else txt_y - h
        
        draw.rectangle([t_left, t_top - 5, t_left + w + 10, t_top + h + 5], fill=(10, 10, 10, 240), outline=color)
        draw.text((t_left + 5, t_top), text, fill=color, font=font_s, align="center")

    # Actions - Optimized Coordinates
    # 08:45-08:50 (Sell)
    draw_tag(80, 500, "08:45-08:50\n開盤下跳 -> 減碼", CYAN, "top")
    
    # 08:55 (Buy)
    draw_tag(105, 410, "08:55\n買盤湧入 -> 加碼至4成", PURPLE, "bottom")
    
    # 09:00 (Buy)
    draw_tag(135, 330, "09:00\n突破 5/5 -> 加碼至5成", PURPLE, "bottom")
    
    # 09:05 (Buy)
    draw_tag(165, 270, "09:05\n收棒加碼至6成\n停損移紅棒低點", PURPLE, "bottom")
    
    # 09:40-09:45 (Sell)
    draw_tag(260, 120, "09:40-09:45\n衝高減碼至6成以下\n隨後降至5成", CYAN, "top")
    
    # 13:00 (Sell)
    draw_tag(960, 280, "13:00\n受 60/20 壓制\n減碼至 4 成以下", CYAN, "top")

    # Summary Boxes on the far right
    user_summary = (
        "【使用者操作總結】\n"
        "1. 開盤劇烈震盪保持彈性減碼。\n"
        "2. 08:55 確認支撐後果斷加碼。\n"
        "3. 關鍵突破點位 (09:00) 擴大優勢。\n"
        "4. 高檔背離/漲勢緩即時獲利了結。\n"
        "5. 尾盤均線壓制且力弱，降碼回夜盤。"
    )
    
    ai_summary = (
        "【AI 結論】\n"
        "- 08:55 支撐 34722 不破後形成 V 轉，\n"
        "  帶量突破 5/5 為極佳進場訊號。\n"
        "- 09:40 遠離均線且正乖離擴大，\n"
        "  符合紀律避免獲利回吐。\n"
        "- 13:00 多頭動能明顯萎縮，\n"
        "  保留現金水位進入夜盤避開不確定性。"
    )

    def draw_box(x, y, text, color, title_color):
        bbox = draw.multiline_textbbox((x, y), text, font=font_m)
        draw.rectangle([bbox[0]-10, bbox[1]-10, bbox[2]+10, bbox[3]+10], fill=(20, 20, 20, 240), outline=color, width=2)
        draw.text((x, y), text, fill=WHITE, font=font_m)
        title = text.split('\n')[0]
        draw.text((x, y), title, fill=title_color, font=font_m)

    draw_box(1080, 520, user_summary, GRAY, WHITE)
    draw_box(1080, 710, ai_summary, PURPLE, PURPLE)

    # Title - Move to right top to avoid clutter
    draw.text((1080, 480), "期貨盤面筆記 (2026-03-02)", fill=WHITE, font=font_l)

    # Save
    img.save(output_path)
    print(f"Annotated V2 saved to: {output_path}")

if __name__ == "__main__":
    annotate_futures()
