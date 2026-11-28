"""Original, deterministic front-page renderer. Build-time only; never used by main.ts.

Requires Pillow and the system DejaVu fonts. All coordinates and news copy are
fixed; the PNG has no clock-dependent metadata or random elements.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
PAPER = '#f5f1e8'
INK = '#191919'
RED = '#963e35'
GRAY = '#595650'
FONT_DIR = Path('/usr/share/fonts/truetype/dejavu')
im = Image.new('RGB', (1024, 1024), PAPER)
d = ImageDraw.Draw(im)


def font(size, serif=False, bold=False):
    family = 'DejaVuSerif' if serif else 'DejaVuSans'
    return ImageFont.truetype(str(FONT_DIR / (family + ('-Bold' if bold else '') + '.ttf')), size)


def text(x, y, copy, size=20, serif=False, bold=False, fill=INK):
    f = font(size, serif, bold)
    assert x + d.textlength(copy, font=f) <= 987, copy
    d.text((x, y), copy, font=f, fill=fill, anchor='lt')


def lines(x, y, copies, size=20, leading=27, **kwargs):
    for i, copy in enumerate(copies):
        text(x, y + i * leading, copy, size, **kwargs)


def rule(y, width=1, color=INK, x1=38, x2=986):
    d.line((x1, y, x2, y), fill=color, width=width)


def kicker(x, y, copy):
    text(x, y, copy, 16, bold=True, fill=RED)


# The masthead and date remain distinct at thumbnail size.
text(38, 28, 'THE DAILY SIGNAL', 73, serif=True, bold=True)
rule(116, 5, RED)
text(38, 132, 'SATURDAY, 28 NOVEMBER 2026', 22, bold=True)
text(797, 136, 'WORLD NEWS', 18, bold=True)
rule(167, 1)

kicker(38, 185, 'TRADE & POWER  /  TRUMP’S TARIFFS, ROUND TWO')
lines(34, 215, ['Tariffs return.', 'His own party resists.'], 65, 75, serif=True, bold=True)
lines(38, 374, [
    'After heavy midterm losses, Republicans signal work with Democrats',
    'to reclaim tariff power for Congress. Beijing defiant; Brussels protests.'
], 23, 30)

lines(38, 447, [
    'Nov. 25: US announces Trade Act Section 301 tariffs',
    'on 14 partners: China, EU, Japan, S. Korea, Taiwan',
    'and others, after the Supreme Court struck down',
    'emergency-powers tariffs in February. Delhi rejects',
    'the label. China’s proposed 20% could double to 40%.'
], 18, 25)

# Proposed, not effective, rates; every bar uses the same zero baseline.
kicker(653, 447, 'PROPOSED TARIFF RATES')
for i, (country, rate) in enumerate([
    ('China', 20), ('S. Korea', 15), ('EU', 15), ('Japan', 15)
]):
    y = 477 + 23 * i
    text(653, y, country, 16)
    d.rectangle((739, y + 2, 739 + rate * 8, y + 15), fill=RED)
    text(907, y, str(rate) + '%', 16, bold=True)
text(653, 574, 'S. Korea: up to 15%', 16, fill=GRAY)
rule(607, 3)

# Two-column court coverage.
kicker(38, 627, 'BROADCASTING  /  UNITED STATES')
lines(38, 655, ['Judge blocks FCC', 'move on ABC'], 33, 39, serif=True, bold=True)
lines(38, 742, [
    'Loren AliKhan grants a preliminary injunction:',
    'eight Disney-owned ABC licences avoid early review.'
], 17, 25)
text(38, 798, 'A blow to Trump’s bid to rein in the broadcaster.', 17, fill=GRAY)

d.line((523, 627, 523, 817), fill='#a29a8c', width=1)
kicker(550, 627, 'HOUSING  /  NEW YORK')
lines(550, 655, ['Court upholds', 'Mamdani rent freeze'], 32, 39, serif=True, bold=True)
lines(550, 742, [
    'A New York state court upholds',
    'Mayor Mamdani’s rent freeze.'
], 21, 28)
rule(835)

# Lower grid: trade data and the two scheduled space missions.
kicker(38, 853, 'ECONOMY  /  OCTOBER')
lines(38, 880, ['US trade deficit', 'widens sharply'], 29, 35, serif=True, bold=True)
lines(38, 957, [
    'AI buildout drives record goods imports;',
    'trade on course to subtract from Q4 growth.'
], 17, 23)

d.line((477, 853, 477, 998), fill='#a29a8c', width=1)
kicker(502, 853, 'SPACE  /  TONIGHT & SUNDAY')
text(502, 880, 'SpaceX launches tonight', 29, serif=True, bold=True)
lines(502, 925, [
    'Falcon 9 • Vandenberg • window: 8:39 PM PT',
    'Classified USSF-380: US Space Force data network.',
    'Sun. 10:47 AM EST: NASA Cygnus CRS-25 carries',
    'about 11,000 lb of supplies to the space station.'
], 17, 23)

im.save(ROOT / 'entry.png', format='PNG', optimize=True, compress_level=9)
print(f'entry.png: {im.width} × {im.height}; {(ROOT / "entry.png").stat().st_size} bytes')
