"""The drawing for each finding, the same ones as src/diagrams.mjs in fortunexbt-landing.

Coordinates are on a 320 by 200 sheet. The numbers come from the data each finding links to.
"""
from PIL import Image, ImageDraw, ImageFont

SMOOTH = 4  # shapes are drawn this many times larger, then scaled down for clean edges


class Sheet:
    def __init__(self, size, project, font, phone):
        self.image = Image.new('RGB', [side * SMOOTH for side in size], project['ground'])
        self.draw, self.scale = ImageDraw.Draw(self.image), size[0] * SMOOTH / 320
        self.ground, self.ink, self.mark = project['ground'], project['ink'], project.get('mark')
        self.font = ImageFont.truetype(font, round((18 if phone else 16) * self.scale))
        self.font.set_variation_by_axes([600])

    def tint(self, colour, opacity):
        return Image.blend(*(Image.new('RGB', (1, 1), c) for c in (self.ground, colour)), opacity).getpixel((0, 0))

    def text(self, x, y, words, anchor='l', colour=None):
        self.draw.text((x * self.scale, y * self.scale), words, colour or self.ink, self.font, anchor=f'{anchor}s')

    def box(self, x, y, w, h, colour=None, outline=None):
        corners = [v * self.scale for v in (x, y, x + w, y + h)]
        self.draw.rounded_rectangle(corners, 3 * self.scale, colour, outline, round(2 * self.scale) if outline else 0)

    def dots(self, count, x, y, step, high, colour):
        """Filled column by column."""
        for i in range(count):
            centre = (x + (i // high + .5) * step) * self.scale, (y + (i % high + .5) * step) * self.scale
            self.draw.circle(centre, step * .36 * self.scale, colour(i))


def doubled(sheet):
    """The rows add up to the total, so counting the total row too doubles the stack."""
    for x in (36, 180):
        for y, h in ((138, 30), (116, 19), (94, 19)):
            sheet.box(x, y, 104, h, sheet.ink)
    sheet.box(180, 15, 104, 74, '#fff')
    sheet.text(232, 58, 'Total row', 'm')
    sheet.text(88, 189, 'Right answer', 'm')
    sheet.text(232, 189, 'What you get', 'm')


def hidden(sheet):
    for x in (16, 168):
        sheet.box(x, 18, 136, 144, outline=sheet.ink)
    sheet.dots(333, 21, 23.5, 7, 19, lambda i: sheet.ink)
    sheet.text(84, 189, 'What’s open', 'm')
    sheet.text(236, 189, 'What netstat shows', 'm')


def fewer(sheet):
    half, faint = sheet.tint(sheet.mark, .45), sheet.tint(sheet.ink, .22)
    sheet.dots(629, 12, 16, 8, 17, lambda i: sheet.mark if i < 80 else half if i < 120 else faint)
    sheet.text(12, 189, 'Worth 80 to 120')
    sheet.text(308, 189, '629 attacks', 'r')


def sent(sheet):
    """Five recorded runs: three calls allowed, one refused, then the calls already on their way."""
    for row, late in enumerate((2, 2, 2, 1, 1)):
        y = 42 + row * 31
        for i in range(3):
            sheet.box(16 + i * 38, y, 30, 22, sheet.tint(sheet.ink, .22))
        sheet.box(142, y, 30, 22, sheet.ink)
        for i in range(late):
            sheet.box(192 + i * 38, y, 30, 22, sheet.mark)
    sheet.text(16, 27, 'Allowed')
    sheet.text(157, 27, 'No', 'm')
    sheet.text(192, 27, 'Already sent')


def drawing(name, project, size, font, phone):
    sheet = Sheet(size, project, font, phone)
    {'doubled': doubled, 'hidden': hidden, 'fewer': fewer, 'sent': sent}[name](sheet)
    return sheet.image.resize(size, Image.LANCZOS)
