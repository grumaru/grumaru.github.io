import sys, cairosvg, io
from PIL import Image, ImageDraw, ImageFont
out = sys.argv[1]
LOGO = '''<path d="M52 106V76M68 106V82L78 72" stroke="#111827" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M44 106H52M68 106H76" stroke="#111827" stroke-width="4.5" stroke-linecap="round"/>
<path d="M36 78L20 68L26 42L44 20L72 24L96 38L98 64L84 82L36 78Z" stroke="#111827" stroke-width="3.6" stroke-linejoin="round"/>
<path d="M26 42L52 44L72 24M52 44L44 20M52 44L36 78M52 44L68 62L96 38M68 62L98 64M68 62L36 78M68 62L84 82M20 68L52 44" stroke="#111827" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
<circle cx="26" cy="42" r="6.5" fill="#5CA93B"/><circle cx="72" cy="24" r="6.5" fill="#5CA93B"/><circle cx="36" cy="78" r="6.5" fill="#5CA93B"/><circle cx="98" cy="64" r="5.5" fill="#5CA93B"/>
<circle cx="52" cy="44" r="7.5" fill="#6A2C70"/><circle cx="20" cy="68" r="6.5" fill="#6A2C70"/><circle cx="84" cy="82" r="7" fill="#6A2C70"/><circle cx="68" cy="62" r="5" fill="#6A2C70"/>
<circle cx="96" cy="38" r="7.5" fill="#1DB9B3"/><circle cx="26" cy="56" r="4.5" fill="#1DB9B3"/>'''
def svg(pad, bg=True, radius=0):
    # logo box 120 + pad on each side
    s = 120 + 2*pad
    bgrect = f'<rect width="{s}" height="{s}" rx="{radius}" fill="#FFFFFF"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-pad} {-pad} {s} {s}"><g transform="translate({-pad} {-pad})">{bgrect}</g><g fill="none">{LOGO}</g></svg>'
def png(svgtxt, size, path):
    cairosvg.svg2png(bytestring=svgtxt.encode(), write_to=path, output_width=size, output_height=size)
png(svg(14), 192, f"{out}/icon-192.png")
png(svg(14), 512, f"{out}/icon-512.png")
png(svg(36), 192, f"{out}/icon-maskable-192.png")   # safe zone ~80%
png(svg(36), 512, f"{out}/icon-maskable-512.png")
png(svg(16), 180, f"{out}/apple-touch-icon.png")
png(svg(8), 48, f"{out}/favicon-48.png")
if len(sys.argv) > 2:  # og image
    W,H = 1200,630
    img = Image.new("RGB",(W,H),"#F2FAF9")
    d = ImageDraw.Draw(img)
    d.rectangle([0,H-14,W,H], fill="#00897B")
    logo = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg(10).encode(), output_width=360, output_height=360)))
    img.paste(logo,(110,135))
    fb = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 76, index=1)
    fr = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc", 36, index=1)
    d.text((530,200),"그루마루 국어학원", font=fb, fill="#00695C")
    d.text((534,320),"모든 학업의 근본 국어", font=fr, fill="#374151")
    d.text((534,375),"홈페이지 · 블로그 · 카카오톡 채널", font=fr, fill="#6B7280")
    img.save(sys.argv[2], quality=90)
