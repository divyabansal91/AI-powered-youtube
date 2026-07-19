from moviepy import ImageClip, AudioFileClip, concatenate_videoclips
from PIL import Image, ImageDraw, ImageFont
import os, textwrap, math, random

# ─────────────────────────────────────────────
#  FONT HELPER  – tries real fonts, falls back
# ─────────────────────────────────────────────
def get_font(size, bold=False):
    candidates = []
    if bold:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
            "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
            "/usr/share/fonts/truetype/ubuntu/Ubuntu-B.ttf",
        ]
    else:
        candidates = [
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/freefont/FreeSans.ttf",
            "/usr/share/fonts/truetype/ubuntu/Ubuntu-R.ttf",
        ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


# ─────────────────────────────────────────────
#  DRAW CENTERED TEXT  (handles anchor="mm")
# ─────────────────────────────────────────────
def draw_centered(draw, x, y, text, font, fill, shadow_color=None):
    bbox = draw.textbbox((0, 0), text, font=font)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    tx = x - w // 2
    ty = y - h // 2
    if shadow_color:
        draw.text((tx + 3, ty + 3), text, font=font, fill=shadow_color)
    draw.text((tx, ty), text, font=font, fill=fill)


# ─────────────────────────────────────────────
#  PARSE SCRIPT
# ─────────────────────────────────────────────
def parse_script(script):
    title, hook, content = "AI Facts Daily", "", ""
    capture = None
    for line in script.split('\n'):
        if line.startswith("Title:"):
            title = line.replace("Title:", "").strip()
            capture = None
        elif line.startswith("Hook:"):
            hook = line.replace("Hook:", "").strip()
            capture = None
        elif line.startswith("Main Content:"):
            content = line.replace("Main Content:", "").strip()
            capture = "content"
        elif capture == "content" and line.strip():
            content += " " + line.strip()
        elif line.startswith("Call to Action:"):
            capture = None
    return title, hook, content.strip()


# ─────────────────────────────────────────────
#  SECTION SELECTOR based on progress
# ─────────────────────────────────────────────
def get_section_text(hook, content, cta_text, progress):
    """Return (section_label, main_text) based on how far into the video we are."""
    if progress < 0.15:
        return "🔥 BREAKING", hook
    elif progress < 0.85:
        # Reveal content words progressively
        words = content.split()
        visible = max(8, int(len(words) * ((progress - 0.15) / 0.70)))
        return "📡 THE FACTS", " ".join(words[:visible])
    else:
        return "🔔 SUBSCRIBE", cta_text


# ─────────────────────────────────────────────
#  BACKGROUND  – deep space grid
# ─────────────────────────────────────────────
def draw_background(draw, size, t):
    W, H = size

    # Base dark gradient (deep navy → black)
    for y in range(H):
        ratio = y / H
        r = int(5  + 10 * ratio)
        g = int(5  + 8  * ratio)
        b = int(25 + 35 * ratio)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    # Animated grid lines
    grid_color = (30, 40, 90)
    spacing = 80
    offset_x = int((t * 15) % spacing)
    offset_y = int((t * 8)  % spacing)
    for x in range(-spacing + offset_x, W + spacing, spacing):
        draw.line([(x, 0), (x, H)], fill=grid_color, width=1)
    for y in range(-spacing + offset_y, H + spacing, spacing):
        draw.line([(0, y), (W, y)], fill=grid_color, width=1)

    # Glowing orbs (floating light blobs)
    orb_data = [
        (0.25, 0.30, 80, 0, 120, 255),
        (0.75, 0.65, 120, 255, 80, 180),
        (0.50, 0.80, 255, 60, 120, 200),
        (0.10, 0.70, 60, 180, 255, 160),
        (0.90, 0.25, 200, 100, 255, 140),
    ]
    for (bx, by, cr, cg, cb, alpha_max) in orb_data:
        px = int(W * bx + 60 * math.sin(t * 0.4 + bx * 5))
        py = int(H * by + 40 * math.cos(t * 0.3 + by * 5))
        for r in range(90, 0, -10):
            brightness = int(alpha_max * (1 - r / 90) * 0.6)
            col = (
                min(255, cr * brightness // 255 + 5),
                min(255, cg * brightness // 255 + 5),
                min(255, cb * brightness // 255 + 10),
            )
            draw.ellipse([px - r, py - r, px + r, py + r], fill=col)

    # Star particles
    random.seed(42)
    for _ in range(120):
        sx = random.randint(0, W)
        sy = random.randint(0, H)
        blink = int(120 + 135 * math.sin(t * 2 + sx * 0.05))
        draw.point((sx, sy), fill=(blink, blink, blink))


# ─────────────────────────────────────────────
#  NEON BORDER  (animated color cycle)
# ─────────────────────────────────────────────
def draw_neon_border(draw, size, t):
    W, H = size
    r = int(128 + 127 * math.sin(t * 1.5))
    g = int(60  + 100 * math.sin(t * 1.5 + 2.1))
    b = int(200 + 55  * math.sin(t * 1.5 + 4.2))
    for i in range(5):
        alpha = 255 - i * 40
        col = (
            min(255, r + i * 5),
            min(255, g + i * 5),
            min(255, b + i * 5),
        )
        draw.rectangle([i * 2, i * 2, W - i * 2, H - i * 2], outline=col, width=2)


# ─────────────────────────────────────────────
#  TOP BANNER  – channel name
# ─────────────────────────────────────────────
def draw_top_banner(draw, size, t):
    W = size[0]
    # Semi-transparent black bar
    draw.rectangle([0, 0, W, 72], fill=(0, 0, 0))
    draw.rectangle([0, 68, W, 72], fill=(int(128 + 127 * math.sin(t * 2)),
                                          int(60  + 100 * math.sin(t * 2 + 2)),
                                          255))
    font = get_font(28, bold=True)
    glow_r = int(180 + 75 * math.sin(t * 3))
    glow_g = int(180 + 75 * math.sin(t * 3 + 1))
    draw_centered(draw, W // 2, 36, "✨  AI FACTS DAILY  ✨",
                  font, (glow_r, glow_g, 80), shadow_color=(0, 0, 0))


# ─────────────────────────────────────────────
#  TITLE BOX
# ─────────────────────────────────────────────
def draw_title_box(draw, size, title, t):
    W = size[0]
    bx1, by1, bx2, by2 = 40, 85, W - 40, 160
    # Background
    draw.rectangle([bx1, by1, bx2, by2], fill=(5, 5, 30))
    # Glowing border
    border_col = (int(100 + 155 * math.sin(t * 2)),
                  int(50  + 80  * math.sin(t * 2 + 1)),
                  255)
    for i in range(3):
        draw.rectangle([bx1 - i, by1 - i, bx2 + i, by2 + i],
                       outline=border_col, width=1)

    font_title = get_font(26, bold=True)
    # Wrap title if long
    title_lines = textwrap.wrap(title, width=55)
    y_offset = (by1 + by2) // 2 - (len(title_lines) - 1) * 16
    for tl in title_lines[:2]:
        draw_centered(draw, W // 2, y_offset, tl,
                      font_title, (255, 240, 100), shadow_color=(0, 0, 0))
        y_offset += 32


# ─────────────────────────────────────────────
#  SECTION LABEL PILL
# ─────────────────────────────────────────────
def draw_section_label(draw, label, t):
    font = get_font(20, bold=True)
    bbox = draw.textbbox((0, 0), label, font=font)
    w = bbox[2] - bbox[0] + 30
    px, py = 50, 172
    col = (int(200 + 55 * math.sin(t * 3)),
           int(80  + 60 * math.sin(t * 3 + 1)),
           255)
    draw.rounded_rectangle([px, py, px + w, py + 34], radius=8, fill=(20, 10, 60))
    draw.rounded_rectangle([px, py, px + w, py + 34], radius=8, outline=col, width=2)
    draw.text((px + 15, py + 7), label, font=font, fill=col)


# ─────────────────────────────────────────────
#  CONTENT TEXT AREA  – word-by-word reveal
# ─────────────────────────────────────────────
def draw_content(draw, size, text, t):
    W, H = size
    font = get_font(27, bold=False)
    font_bold = get_font(27, bold=True)

    lines = textwrap.wrap(text, width=46)
    y_start = 215
    line_h = 52

    max_lines = (H - 160 - y_start) // line_h
    lines = lines[:max_lines]

    for idx, line in enumerate(lines):
        y = y_start + idx * line_h
        # Highlight last (newest) line slightly
        if idx == len(lines) - 1:
            fill_col = (255, 255, 255)
            used_font = font_bold
        else:
            fade = max(160, 255 - (len(lines) - 1 - idx) * 18)
            fill_col = (fade, fade, min(255, fade + 30))
            used_font = font

        # Shadow
        draw.text((42, y + 2), line, font=used_font, fill=(0, 0, 0))
        draw.text((40, y),     line, font=used_font, fill=fill_col)


# ─────────────────────────────────────────────
#  PROGRESS BAR
# ─────────────────────────────────────────────
def draw_progress_bar(draw, size, progress, t):
    W, H = size
    bx1, by1, bx2, by2 = 40, H - 50, W - 40, H - 28
    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=10, fill=(15, 15, 40))

    bar_w = int((bx2 - bx1) * progress)
    if bar_w > 4:
        bar_r = int(100 + 155 * math.sin(t * 2))
        bar_g = int(50  + 80  * math.sin(t * 2 + 2))
        draw.rounded_rectangle([bx1, by1, bx1 + bar_w, by2],
                                radius=10, fill=(bar_r, bar_g, 255))
        # Shine dot at tip
        shine_x = bx1 + bar_w
        draw.ellipse([shine_x - 8, by1 - 4, shine_x + 8, by2 + 4],
                     fill=(255, 255, 255))

    draw.rounded_rectangle([bx1, by1, bx2, by2], radius=10,
                            outline=(80, 80, 150), width=2)

    # Percentage label
    font_sm = get_font(18)
    pct = f"{int(progress * 100)}%"
    draw.text((W - 80, H - 48), pct, font=font_sm, fill=(180, 180, 220))


# ─────────────────────────────────────────────
#  MAIN FRAME BUILDER
# ─────────────────────────────────────────────
def create_frame(title, hook, content, frame_num, total_frames,
                 size=(1280, 720)):
    progress = frame_num / max(total_frames - 1, 1)
    t = progress * 2 * math.pi          # animation phase

    img = Image.new('RGB', size, color=(5, 5, 20))
    draw = ImageDraw.Draw(img)

    # ── layers ──────────────────────────────
    draw_background(draw, size, t)
    draw_neon_border(draw, size, t)
    draw_top_banner(draw, size, t)
    draw_title_box(draw, size, title, t)

    cta = "Like & Subscribe for daily AI facts! 🔔"
    section_label, display_text = get_section_text(hook, content, cta, progress)
    draw_section_label(draw, section_label, t)
    draw_content(draw, size, display_text, t)
    draw_progress_bar(draw, size, progress, t)

    return img


# ─────────────────────────────────────────────
#  RUN
# ─────────────────────────────────────────────
def run():
    with open("output/script.txt", "r") as f:
        script = f.read()

    title, hook, content = parse_script(script)
    print(f"📌 Title  : {title}")
    print(f"📌 Hook   : {hook[:60]}...")

    os.makedirs("output/videos", exist_ok=True)
    os.makedirs("output/frames", exist_ok=True)

    audio       = AudioFileClip("output/audio/voice.mp3")
    duration    = audio.duration
    fps         = 24
    total_frames = int(duration * fps)

    print(f"🎬 Duration: {duration:.1f}s  |  Frames: {total_frames}  |  FPS: {fps}")
    print("🎨 Creating frames...")

    frame_clips = []
    step = max(1, fps // 4)   # 6 unique frames per second (smooth text reveal)

    for i in range(0, total_frames, step):
        img        = create_frame(title, hook, content, i, total_frames)
        frame_path = f"output/frames/frame_{i:06d}.png"
        img.save(frame_path, optimize=False)
        clip       = ImageClip(frame_path, duration=step / fps)
        frame_clips.append(clip)

        if i % (fps * 5) == 0:
            pct = int(i / total_frames * 100)
            print(f"  ⏳ {pct}% done...")

    print("🔗 Combining clips + audio...")
    final_video = concatenate_videoclips(frame_clips)
    final_video = final_video.with_audio(audio)

    output_path = "output/videos/final_video.mp4"
    final_video.write_videofile(
        output_path,
        fps=fps,
        codec="libx264",
        audio_codec="aac",
        preset="fast",
        ffmpeg_params=["-crf", "20"],
    )
    print("✅ Professional video generated!")
    print(f"📁 Saved → {output_path}")


if __name__ == "__main__":
    run()