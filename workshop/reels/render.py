#!/usr/bin/env python3
"""Render short vertical reels (1080x1920, 30 fps, MP4) for the WS-001 venture.

Text-motion only: no voiceover, music or stock footage. Add those in CapCut,
Instagram or TikTok after export. Copy lives in REELS below and mirrors
scripts.md; edit both together.

Usage:  python3 render.py            # render every reel into ./out
        python3 render.py employer   # render one reel by key
Needs:  Pillow, ffmpeg on PATH, the Inter font (falls back to DejaVu Sans).
"""
import math
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")

# Placeholder until the venture has a name. Shown small on every frame.
BRAND = "Frontline job simulations"
CTA_HANDLE = "DM “PILOT”"

INK = (14, 26, 43)
PAPER = (245, 241, 232)
AMBER = (255, 181, 71)
TEAL = (46, 196, 182)
MUTED = (150, 162, 178)
CORAL = (255, 107, 94)

FONT_DIRS = ["/usr/share/fonts/opentype/inter", "/usr/share/fonts/truetype/dejavu"]
_font_cache = {}


def font(weight, size):
    key = (weight, size)
    if key not in _font_cache:
        names = {
            "black": ["InterDisplay-Black.otf", "Inter-Black.otf", "InterDisplay-Bold.otf", "DejaVuSans-Bold.ttf"],
            "bold": ["InterDisplay-Bold.otf", "Inter-Bold.otf", "DejaVuSans-Bold.ttf"],
            "semi": ["Inter-SemiBold.otf", "Inter-Bold.otf", "DejaVuSans-Bold.ttf"],
            "reg": ["Inter-Regular.otf", "DejaVuSans.ttf"],
        }[weight]
        for d in FONT_DIRS:
            for n in names:
                p = os.path.join(d, n)
                if os.path.exists(p):
                    _font_cache[key] = ImageFont.truetype(p, size)
                    break
            if key in _font_cache:
                break
        else:
            _font_cache[key] = ImageFont.load_default()
    return _font_cache[key]


# ---------------------------------------------------------------- easing
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_in_out(x):
    x = clamp(x)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


def mix(c1, c2, a):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * a) for i in range(3))


# ---------------------------------------------------------------- text layout
def tokens(text):
    """Split '*word*' markup into (word, highlighted) pairs, keeping '\n'."""
    out = []
    for raw_line in text.split("\n"):
        hl = False
        for w in raw_line.split(" "):
            if not w:
                continue
            start = w.startswith("*")
            end = w.endswith("*") and len(w) > 1
            if start:
                hl = True
            out.append((w.strip("*"), hl))
            if end or (start and w.count("*") == 2):
                hl = False
        out.append(("\n", False))
    return out[:-1]


def wrap(text, f, max_w, draw):
    lines, cur, cur_w = [], [], 0
    space = draw.textlength(" ", font=f)
    for word, hl in tokens(text):
        if word == "\n":
            lines.append(cur)
            cur, cur_w = [], 0
            continue
        ww = draw.textlength(word, font=f)
        if cur and cur_w + space + ww > max_w:
            lines.append(cur)
            cur, cur_w = [], 0
        cur.append((word, hl, ww))
        cur_w += ww + (space if len(cur) > 1 else 0)
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(img, draw, text, t, *, y, size=96, weight="black", color=PAPER,
                    accent=AMBER, align="left", stagger=0.09, x=90, max_w=None, delay=0.0):
    """Animated text: each line slides up and fades in, staggered."""
    f = font(weight, size)
    max_w = max_w or (W - 2 * x)
    lines = wrap(text, f, max_w, draw)
    lh = int(size * 1.14)
    space = draw.textlength(" ", font=f)
    bg = img.getpixel((5, H - 5))
    for i, line in enumerate(lines):
        p = ease_out((t - delay - i * stagger) / 0.45)
        if p <= 0:
            continue
        dy = int((1 - p) * 60)
        line_w = sum(w for _, _, w in line) + space * (len(line) - 1)
        lx = x if align == "left" else (W - line_w) / 2
        for word, hl, ww in line:
            c = mix(bg, accent if hl else color, p)
            draw.text((lx, y + i * lh + dy), word, font=f, fill=c)
            lx += ww + space
    return y + len(lines) * lh


def chrome(draw, progress, dark=True):
    """Progress bar and brand tag that sit on every frame."""
    fg = PAPER if dark else INK
    track = (255, 255, 255, 40) if dark else (0, 0, 0, 40)
    draw.rounded_rectangle((90, 110, W - 90, 118), radius=4, fill=mix(INK if dark else AMBER, fg, 0.18))
    draw.rounded_rectangle((90, 110, 90 + int((W - 180) * progress), 118), radius=4, fill=fg)
    draw.text((90, 150), BRAND.upper(), font=font("semi", 30), fill=mix(INK if dark else AMBER, fg, 0.6))


# ---------------------------------------------------------------- scene types
def scene_text(text, sub=None, bg=INK, fg=PAPER, accent=AMBER, size=104, y=None, kicker=None):
    def draw_fn(img, draw, t, dur):
        img.paste(bg, (0, 0, W, H))
        top = y if y is not None else 700
        if kicker:
            p = ease_out(t / 0.4)
            draw.text((90, top - 110), kicker, font=font("semi", 40), fill=mix(bg, accent, p))
        end = draw_text_block(img, draw, text, t, y=top, size=size, color=fg, accent=accent)
        if sub:
            draw_text_block(img, draw, sub, t, y=end + 60, size=52, weight="semi",
                            color=mix(bg, fg, 0.75), accent=accent, delay=0.5)
    draw_fn.dark = bg == INK
    return draw_fn


def scene_list(title, items, bg=INK, fg=PAPER, accent=TEAL, marker="x"):
    def draw_fn(img, draw, t, dur):
        img.paste(bg, (0, 0, W, H))
        y = draw_text_block(img, draw, title, t, y=640, size=92, color=fg, accent=AMBER)
        y += 70
        for i, it in enumerate(items):
            p = ease_out((t - 0.5 - i * 0.35) / 0.4)
            if p <= 0:
                continue
            dx = int((1 - p) * 80)
            cy = y + i * 130
            draw.ellipse((90 + dx, cy + 4, 160 + dx, cy + 74), fill=mix(bg, accent, p))
            mc, ink = (125 + dx, cy + 39), mix(bg, INK, p)
            if marker == "x":
                draw.line((mc[0] - 14, mc[1] - 14, mc[0] + 14, mc[1] + 14), fill=ink, width=7)
                draw.line((mc[0] - 14, mc[1] + 14, mc[0] + 14, mc[1] - 14), fill=ink, width=7)
            else:
                draw.line((mc[0] - 16, mc[1] + 1, mc[0] - 4, mc[1] + 13, mc[0] + 17, mc[1] - 12), fill=ink, width=7)
            draw.text((200 + dx, cy + 6), it, font=font("semi", 58), fill=mix(bg, fg, p))
    draw_fn.dark = bg == INK
    return draw_fn


def scene_big_number(number, label, source, bg=INK):
    def draw_fn(img, draw, t, dur):
        img.paste(bg, (0, 0, W, H))
        p = ease_out(t / 0.6)
        size = 230
        while draw.textlength(number, font=font("black", size)) > W - 180:
            size -= 10
        f = font("black", size)
        nw = draw.textlength(number, font=f)
        draw.text(((W - nw) / 2, 560 + (1 - p) * 80), number, font=f, fill=mix(bg, AMBER, p))
        draw_text_block(img, draw, label, t, y=880, size=70, weight="bold", align="center", delay=0.35)
        q = ease_out((t - 0.9) / 0.5)
        sf = font("reg", 32)
        sw = draw.textlength(source, font=sf)
        draw.text(((W - sw) / 2, 1500), source, font=sf, fill=mix(bg, MUTED, q))
    draw_fn.dark = True
    return draw_fn


def scene_phone(caller, line, options, pick, bg=INK):
    """Mock of one simulation step on a phone: a caller bubble and three choices."""
    def draw_fn(img, draw, t, dur):
        img.paste(bg, (0, 0, W, H))
        p = ease_out(t / 0.5)
        px, py, pw, ph = 170, 300 + int((1 - p) * 120), 740, 1340
        draw.rounded_rectangle((px - 14, py - 14, px + pw + 14, py + ph + 14), radius=86, fill=(40, 52, 70))
        draw.rounded_rectangle((px, py, px + pw, py + ph), radius=74, fill=PAPER)
        draw.rounded_rectangle((px + pw / 2 - 70, py + 26, px + pw / 2 + 70, py + 52), radius=13, fill=(40, 52, 70))
        # header
        draw.text((px + 60, py + 100), "Scenario 2 of 4", font=font("semi", 30), fill=MUTED)
        draw.text((px + 60, py + 142), caller, font=font("bold", 44), fill=INK)
        # caller bubble
        q = ease_out((t - 0.4) / 0.4)
        if q > 0:
            bf = font("semi", 38)
            lines = wrap(line, bf, pw - 200, draw)
            bh = 50 * len(lines) + 50
            by = py + 240
            draw.rounded_rectangle((px + 50, by, px + pw - 70, by + bh), radius=34, fill=mix(PAPER, CORAL, q * 0.22))
            for i, ln in enumerate(lines):
                draw.text((px + 85, by + 26 + i * 50), " ".join(w for w, _, _ in ln), font=bf,
                          fill=mix(PAPER, INK, q))
            oy = by + bh + 70
            draw.text((px + 60, oy), "What do you do?", font=font("bold", 40), fill=mix(PAPER, INK, q))
            oy += 80
            of = font("semi", 34)
            for i, opt in enumerate(options):
                r = ease_out((t - 1.0 - i * 0.25) / 0.35)
                if r <= 0:
                    continue
                chosen = i == pick and t > 2.4
                pulse = 0.5 + 0.5 * math.sin((t - 2.4) * 8) if chosen else 0
                olines = wrap(opt, of, pw - 190, draw)
                oh = 46 * len(olines) + 44
                fill = mix(PAPER, TEAL, 0.25 + 0.1 * pulse) if chosen else mix(PAPER, (225, 220, 210), r)
                edge = TEAL if chosen else mix(PAPER, (200, 194, 182), r)
                draw.rounded_rectangle((px + 50, oy, px + pw - 50, oy + oh), radius=26, fill=fill, outline=edge, width=4)
                for j, ln in enumerate(olines):
                    draw.text((px + 85, oy + 22 + j * 46), " ".join(w for w, _, _ in ln), font=of,
                              fill=mix(PAPER, INK, r))
                oy += oh + 26
        # caption below phone
        c = ease_out((t - 2.6) / 0.4)
        cf = font("bold", 50)
        cap = "No right personality. Just what you'd do."
        cw = draw.textlength(cap, font=cf)
        draw.text(((W - cw) / 2, 1730), cap, font=cf, fill=mix(bg, AMBER, c))
    draw_fn.dark = True
    return draw_fn


def scene_cta(headline, sub, button, bg=AMBER, fg=INK):
    def draw_fn(img, draw, t, dur):
        img.paste(bg, (0, 0, W, H))
        end = draw_text_block(img, draw, headline, t, y=560, size=100, color=fg, accent=PAPER)
        end = draw_text_block(img, draw, sub, t, y=end + 50, size=50, weight="semi",
                              color=mix(bg, fg, 0.8), delay=0.4)
        p = ease_out((t - 0.9) / 0.4)
        if p > 0:
            bf = font("bold", 56)
            bw = draw.textlength(button, font=bf) + 120
            s = 0.9 + 0.1 * p + 0.02 * math.sin(t * 5) * p
            bx, by = 90, end + 110
            draw.rounded_rectangle((bx, by, bx + bw * s, by + 130 * s), radius=int(65 * s), fill=mix(bg, INK, p))
            draw.text((bx + 60 * s, by + 34 * s), button, font=bf, fill=mix(bg, AMBER, p))
    draw_fn.dark = False
    return draw_fn


# ---------------------------------------------------------------- reels
# Every factual line traces to the WS-001 memos or the research report.
# Nothing here claims validated prediction: the venture has no validity evidence yet.
REELS = {
    "employer": [
        (3.0, scene_text("A CV can’t show you how someone handles an *angry* *caller.*",
                         kicker="HIRING SUPPORT AGENTS?")),
        (3.4, scene_list("Online screening tests are *easy* *to* *game.*",
                         ["AI answers", "Proxy test-takers", "Answers shared on WhatsApp"], accent=CORAL)),
        (2.6, scene_text("So watch them *do* *the* *job* instead.", size=112, y=760)),
        (4.4, scene_phone("Caller: Mrs Adeyemi",
                          "“I sent ₦25,000 this morning and it hasn’t arrived. This is my third call!”",
                          ["Tell her it’s a network issue and to wait.",
                           "Take the reference, check the status, give her a time.",
                           "Transfer her to a supervisor."], pick=1)),
        (3.6, scene_list("Built for your candidates", ["About 12 minutes", "Low-end Android", "English or Pidgin", "Under 3 MB of data"],
                         accent=TEAL, marker="check")),
        (3.6, scene_text("Scores stay *hidden* from hiring until the validation study passes.",
                         sub="We test fairness across languages and devices first.", size=88)),
        (4.0, scene_cta("Contact centre or support team in *Lagos?*",
                        "We’re choosing pilot partners for 2027.", CTA_HANDLE)),
    ],
    "candidate": [
        (3.0, scene_text("Applying for a *customer* *support* job?",
                         sub="Here’s what the new test looks like.", kicker="FOR JOB SEEKERS")),
        (3.0, scene_list("No more…", ["Trick maths", "Long essays", "“Pick your personality”"], accent=CORAL)),
        (4.4, scene_phone("Customer: Emeka",
                          "“I don send ₦25,000 since morning, e never enter! Na third time I dey call!”",
                          ["Tell am say na network wahala.",
                           "Collect the reference, check am, give am time.",
                           "Pass am to supervisor."], pick=1)),
        (3.4, scene_list("You handle real situations", ["On your own phone", "In English or Pidgin", "About 12 minutes"],
                         accent=TEAL, marker="check")),
        (3.8, scene_text("You’re told *what* *data* we collect and why.",
                         sub="A person reviews decisions, and you can ask for a review.", size=92)),
        (3.4, scene_cta("Show what you *can* *do.*", "Not just what’s on your CV.", "Coming 2027")),
    ],
    "whynow": [
        (2.8, scene_text("Nigeria just changed the rules for *PoS* *agents.*", kicker="WHY NOW")),
        (3.4, scene_big_number("1 Apr 2026", "Each agent may serve *one* network only.",
                               "CBN exclusivity rule, reported by TechCabal, Oct 2025")),
        (3.2, scene_big_number("400k+", "agents in one network alone.",
                               "Moniepoint figure, reported by TechCabal, Oct 2025")),
        (3.2, scene_text("Each network now answers for its agents’ *conduct.*", size=100)),
        (3.4, scene_list("Today’s screening:", ["Aptitude tests", "Easy to cheat", "Says little about conduct"],
                         accent=CORAL)),
        (3.6, scene_text("We’re building short *behavioural* *job* *simulations.*",
                         sub="Offline on low-end Android. Validated before any score is used.", size=96)),
        (3.6, scene_cta("Follow the *validation* *study.*", "Building in public from Lagos.", "Follow along")),
    ],
}


def render(key):
    scenes = REELS[key]
    total = sum(d for d, _ in scenes)
    n = int(total * FPS)
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f"reel-{key}.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
           "-shortest", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", path]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    img = Image.new("RGB", (W, H))
    draw = ImageDraw.Draw(img)
    starts, acc = [], 0.0
    for d, _ in scenes:
        starts.append(acc)
        acc += d
    for i in range(n):
        g = i / FPS
        k = max(j for j, s in enumerate(starts) if s <= g)
        dur, fn = scenes[k]
        local = g - starts[k]
        fn(img, draw, local, dur)
        chrome(draw, g / total, dark=getattr(fn, "dark", True))
        # fade out each scene in its last 0.2 s for a soft cut
        fade = clamp((dur - local) / 0.2)
        if fade < 1 and k < len(scenes) - 1:
            img = Image.blend(Image.new("RGB", (W, H), INK), img, fade)
            draw = ImageDraw.Draw(img)
        proc.stdin.write(img.tobytes())
        img = Image.new("RGB", (W, H))
        draw = ImageDraw.Draw(img)
    proc.stdin.close()
    if proc.wait() != 0:
        sys.exit(f"ffmpeg failed for {key}")
    # poster frame for previews
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "2.2", "-i", path,
                    "-frames:v", "1", "-vf", "scale=540:-1", os.path.join(OUT, f"reel-{key}.jpg")], check=True)
    print(f"{path}  {total:.1f}s  {os.path.getsize(path) / 1e6:.1f} MB")


if __name__ == "__main__":
    for k in (sys.argv[1:] or REELS):
        render(k)
