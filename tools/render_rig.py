"""Draw the amp and the six pedals on the profile README.

Run: uv run --with fonttools --no-project python tools/render_rig.py

Text becomes outlines because GitHub shows SVGs through <img>, where web fonts never load.
Every pedal carries its own background, so one file works on light and dark pages.
"""
from html import escape
from math import cos, radians, sin
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = {k: TTFont(ROOT / f"tools/fonts/{f}.woff") for k, f in
         {"text": "barlow-condensed-500", "bold": "barlow-condensed-700", "logo": "damion-400"}.items()}

INK, PAPER = "#14181d", "#ffffff"
LIT, UNLIT, BAD, DIAL = "#ffb627", "#434d59", "#ff7a59", "#14181d"
CABLE = "#7c8796"
W, H, JACK = 320, 424, 226  # Pedal canvas, and the height where its cables plug in.


class Svg:
    def __init__(self, w, h, title):
        self.w, self.h, self.title = w, h, title
        self.parts, self.defs, self.glyphs, self.motion = [], [], {}, []

    def add(self, *markup):
        self.parts += markup

    def text(self, x, y, text, size, fill=INK, font="text", anchor="start", fit=None, attrs=""):
        """Draw text as shared glyph outlines and return its width. `fit` shrinks it to a maximum width."""
        face = FONTS[font]
        cmap, glyphs, advance = face.getBestCmap(), face.getGlyphSet(), face["hmtx"]
        names = [cmap[ord(c)] for c in text]
        units = sum(advance[n][0] for n in names)
        k = size / face["head"].unitsPerEm
        if fit:
            k = min(k, fit / units)
        x -= {"start": 0, "middle": units * k / 2, "end": units * k}[anchor]
        out, pos = [], 0
        for char, name in zip(text, names):
            pen = SVGPathPen(glyphs, ntos=lambda v: f"{v:g}")
            glyphs[name].draw(pen)
            if pen.getCommands():
                ref = f"{font[0]}{ord(char):x}"
                self.glyphs[ref] = pen.getCommands()
                out.append(f'<use href="#{ref}" x="{pos}"/>')
            pos += advance[name][0]
        self.add(f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({k:.5g} {-k:.5g})" {attrs}>'
                 f'{"".join(out)}</g>')
        return units * k

    def rect(self, x, y, w, h, fill, r=0, attrs=""):
        self.add(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r:g}" fill="{fill}" {attrs}/>')

    def circle(self, x, y, r, fill, attrs=""):
        self.add(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{fill}" {attrs}/>')

    def path(self, d, stroke, w, attrs=""):
        self.add(f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{w:g}" stroke-linecap="round" {attrs}/>')

    def gradient(self, name, stops, kind="linear", attrs='x1="0" y1="0" x2="0" y2="1"'):
        inner = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
        self.defs.append(f'<{kind}Gradient id="{name}" {attrs}>{inner}</{kind}Gradient>')

    def save(self, name):
        glyphs = "".join(f'<path id="{k}" d="{d}"/>' for k, d in sorted(self.glyphs.items()))
        # Everything is drawn in its final state. Motion only describes where it starts.
        style = f'<style>@media (prefers-reduced-motion:no-preference){{{"".join(self.motion)}}}</style>'
        (ROOT / "assets" / f"{name}.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
            f'height="{self.h}" role="img" aria-label="{escape(self.title, quote=True)}">'
            f'<title>{escape(self.title)}</title>{style}<defs>{glyphs}{"".join(self.defs)}</defs>'
            f'{"".join(self.parts)}</svg>\n', encoding="utf-8")


def metal(s):
    s.gradient("metal", [(0, "#f4f6f8"), (.45, "#b9c1ca"), (1, "#7f8994")])
    s.gradient("barrel", [(0, "#8d97a3"), (.35, "#eef1f4"), (1, "#77818d")])
    s.gradient("barrelx", [(0, "#8d97a3"), (.35, "#eef1f4"), (1, "#77818d")], attrs="")


def cable(s, d, delay):
    """A patch cable, and the one pulse of signal that runs through it toward the amp."""
    s.path(d, CABLE, 7)
    s.path(d, LIT, 4, f'pathLength="100" stroke-dasharray="40 200" opacity="0" '
                      f'class="pulse" style="animation-delay:{delay:.2f}s"')


def angle(share):
    return -135 + 270 * share


def polar(cx, cy, r, deg):
    return cx + r * sin(radians(deg)), cy - r * cos(radians(deg))


def dial(s, cx, cy, r, count, before, after, label, delay, lit=LIT):
    """A knob with one tick per unit. Lit ticks show the result and the white notch shows the start."""
    s.circle(cx, cy, r, DIAL)
    s.circle(cx, cy, r - 1, "none", 'stroke="#fff" stroke-opacity=".16" stroke-width="2"')
    inner, outer, turn = r * .69, r * .86, 1.5
    low, high = sorted((before, after))
    for i in range(count):
        a = angle((i + .5) / count)
        (x1, y1), (x2, y2) = polar(cx, cy, inner, a), polar(cx, cy, outer, a)
        on, attrs = i + .5 < after, ""
        if low <= i + .5 < high:
            passed = (i + .5 - before) / (after - before)
            attrs = (f'class="{"on" if on else "off"}" '
                     f'style="animation-delay:{delay + turn * passed:.2f}s"')
        s.add(f'<path d="M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}" stroke="{lit if on else UNLIT}" '
              f'stroke-width="{min(5, 270 * .0135 * r / count):.1f}" {attrs}/>')
    a = angle(before / count)
    tip, left, right = polar(cx, cy, outer + 1, a), polar(cx, cy, r + 5, a - 430 / r), polar(cx, cy, r + 5, a + 430 / r)
    s.add(f'<path d="M{tip[0]:.1f} {tip[1]:.1f}L{left[0]:.1f} {left[1]:.1f}L{right[0]:.1f} {right[1]:.1f}Z" '
          f'fill="#fff" stroke="{DIAL}" stroke-width="2" stroke-linejoin="round"/>')
    k = r * .56
    s.circle(cx, cy + 2, k, "#05070a")
    s.circle(cx, cy, k, "#2a313a", f'stroke="#55606d" stroke-width="{k * .1:.1f}" stroke-dasharray="{k * .09:.1f} {k * .09:.1f}"')
    s.circle(cx, cy, k * .76, "url(#metal)")
    s.add(f'<g style="transform:rotate({angle(after / count):.1f}deg);transform-origin:{cx}px {cy}px">'
          f'<g class="turn" style="--from:{angle(before / count) - angle(after / count):.1f}deg;'
          f'transform-origin:{cx}px {cy}px;animation-delay:{delay:.2f}s">'
          f'<path d="M{cx} {cy - k * .2:.1f}V{cy - k * .95:.1f}" stroke="{INK}" stroke-width="{k * .15:.1f}" stroke-linecap="round"/></g></g>')
    s.text(cx, cy + r * .86, label, r * .23 if r > 70 else 15, PAPER, "bold", "middle")


def readout(s, x, y, value, size, fill):
    """Text with ` > ` drawn as an arrow, centered on x."""
    parts = value.split(" > ")
    face, gap = FONTS["bold"], size * .86
    widths = [sum(face["hmtx"][face.getBestCmap()[ord(c)]][0] for c in p) * size / 1000 for p in parts]
    left = x - (sum(widths) + gap * (len(parts) - 1)) / 2
    for i, (part, w) in enumerate(zip(parts, widths)):
        if i:
            a, b, m, h = left - gap * .78, left - gap * .22, y - size * .33, size * .15
            s.add(f'<path d="M{a:.1f} {m:.1f}H{b:.1f}m{-h:.1f} {-h:.1f}l{h:.1f} {h:.1f}l{-h:.1f} {h:.1f}" fill="none" '
                  f'stroke="{fill}" stroke-width="{size * .085:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
        s.text(left, y, part, size, fill, "bold")
        left += w + gap


def twin(s, delay):
    """Distillation moved two numbers, so the pedal gets two knobs."""
    s.text(160, 62, "64 MATH PROBLEMS", 19, PAPER, "bold", "middle")
    for x, before, after, label, lit in ((101, 9, 18, "RIGHT", LIT), (219, 0, 21, "CUT OFF", BAD)):
        dial(s, x, 138, 54, 64, before, after, label, delay, lit)
        readout(s, x, 262, f"{before} > {after}", 40, PAPER)


def dips(s, delay):
    """Ten switches, one for each trainer setting the pull request fills in."""
    s.text(160, 70, "TRAINER SETTINGS", 19, INK, "bold", "middle")
    s.rect(50, 86, 220, 92, "#c42f3b", 6)
    s.rect(50, 86, 220, 3, "#fff", 1, 'opacity=".3"')
    s.text(58, 103, "ON", 14, PAPER, "bold")
    for i in range(10):
        x = 58 + i * 20.9
        s.rect(x, 110, 15, 42, "#4f0e15", 2)
        s.add(f'<g class="flip" style="animation-delay:{delay + .13 * i:.2f}s">')
        s.rect(x + 1.5, 112, 12, 18, "#f6f7f8", 2)
        s.add("</g>")
        s.text(x + 7.5, 170, str(i + 1), 14, PAPER, "bold", "middle")
    s.text(160, 204, "OPEN PULL REQUEST", 19, INK, "bold", "middle")


def pedal(name, title, color, dark, ink, order, controls, value, note, label, ends):
    s = Svg(W, H, title)
    metal(s)
    s.gradient("body", [(0, color), (1, dark)], attrs='x1="0" y1="0" x2=".25" y2="1"')
    s.gradient("dome", [(0, "#ffffff"), (.5, "#c3cad2"), (1, "#6f7985")], "radial", 'cx=".38" cy=".32" r=".75"')
    delay = .2 * order
    for d in ends(s):
        cable(s, d, delay)
    for x, flip in ((14, 1), (288, -1)):
        s.rect(x, JACK - 7, 18, 14, "url(#barrel)", 3)
        s.rect(x + (15 if flip > 0 else -3), JACK - 11, 9, 22, "url(#barrel)", 2)
    s.rect(38, 18, 244, 396, dark, 20)
    s.rect(38, 12, 244, 394, "url(#body)", 20)
    s.rect(39.5, 13.5, 241, 391, "none", 18.5, 'stroke="#fff" stroke-opacity=".38" stroke-width="2"')
    for x in (54, 266):
        for y in (28, 390):
            s.circle(x, y, 6, "url(#metal)")
            s.path(f"M{x - 3} {y - 2}L{x + 3} {y + 2}", "#4a535e", 1.6)
    controls(s, delay + .35)
    if value:
        readout(s, 160, 268, value, 50, ink)
    s.text(160, 293, note, 20, ink, anchor="middle", fit=222)
    s.rect(54, 306, 212, 2, ink, 1, 'opacity=".28"')
    s.text(160, 342, label, 36, ink, "bold", "middle", fit=216)
    s.circle(160, 378, 21, "#55606c")
    s.circle(160, 377, 19, "url(#metal)")
    s.circle(160, 375, 13.5, "url(#dome)")
    s.circle(112, 377, 8, "#2a1113")
    s.add(f'<g class="led" style="animation-delay:{delay + .25:.2f}s">')
    s.circle(112, 377, 13, "#ff4a3d", 'opacity=".28"')
    s.circle(112, 377, 6, "#ff5b4d")
    s.circle(110, 375, 2, "#ffe3df")
    s.add("</g>")
    s.motion.append(
        f"@keyframes on{{from{{stroke:{UNLIT}}}}}@keyframes off{{from{{stroke:{LIT}}}}}"
        "@keyframes turn{from{transform:rotate(var(--from))}}@keyframes led{from{opacity:0}}"
        "@keyframes flip{from{transform:translateY(20px)}}"
        "@keyframes pulse{from{opacity:1;stroke-dashoffset:40}to{opacity:1;stroke-dashoffset:-100}}"
        ".on{animation:on .05s step-end both}.off{animation:off .05s step-end both}"
        ".turn{animation:turn 1.5s linear both}.led{animation:led .12s both}"
        ".flip{animation:flip .14s ease-out both}.pulse{animation:pulse .3s linear}")
    s.save(name)


L, R, Y = 14, 306, JACK
# Row one runs right to left into the amp. Row two feeds it from a loose plug.
TO_LEFT, FROM_LEFT = f"M{L} {Y}Q7 {Y + 5} 0 {Y + 5}", f"M0 {Y + 5}Q7 {Y + 5} {L} {Y}"
TO_RIGHT, FROM_RIGHT = f"M{R} {Y}Q313 {Y + 5} 320 {Y + 5}", f"M320 {Y + 5}Q313 {Y + 5} {R} {Y}"


def loose_plug(s):
    s.rect(3.5, 340, 11, 30, "url(#barrelx)", 2.5)
    s.rect(6.5, 370, 5, 20, "url(#barrelx)", 2)
    return [f"M9 338V{Y + 16}Q9 {Y} {L} {Y}", TO_RIGHT]


def amp():
    s = Svg(960, 300, "Isaac Goldin. I build AI systems and measure what works. "
                      "Data Science at Rutgers–New Brunswick.")
    metal(s)
    s.gradient("tolex", [(0, "#39424e"), (1, "#242b34")])
    s.gradient("lamp", [(0, "#fff1c9"), (.45, "#ffb627"), (1, "#c26a00")], "radial", 'cx=".4" cy=".35" r=".7"')
    s.defs.append('<pattern id="grain" width="9" height="9" patternUnits="userSpaceOnUse">'
                  '<path d="M1 2l3 1M6 1l2 2M2 6l2 2M6 6l2-1" stroke="#fff" stroke-opacity=".07" stroke-width="1.3"/></pattern>'
                  '<pattern id="weave" width="12" height="8" patternUnits="userSpaceOnUse">'
                  '<path d="M0 2h7M6 6h6M0 6h1" stroke="#fff" stroke-width="2" stroke-opacity=".5"/>'
                  '<path d="M7 2h5M1 6h5" stroke="#98a3ae" stroke-width="2" stroke-opacity=".3"/></pattern>')
    cable(s, "M9 300V240", 1.2)
    s.path("M396 24Q400 7 420 7H540Q560 7 564 24", "#4a5461", 13)
    s.path("M402 20Q406 7 420 7H540Q554 7 558 20", "#6a7684", 2, 'stroke-dasharray="7 6"')
    for x in (384, 548):
        s.rect(x, 14, 28, 12, "url(#metal)", 3)
    s.rect(4, 20, 952, 270, "#171c22", 24)
    s.rect(4, 18, 952, 268, "url(#tolex)", 24)
    s.rect(4, 18, 952, 268, "url(#grain)", 24)
    s.rect(5, 19, 950, 266, "none", 23, 'stroke="#fff" stroke-opacity=".2" stroke-width="2"')
    for x, y, a, b in ((4, 18, 1, 1), (956, 18, -1, 1), (4, 286, 1, -1), (956, 286, -1, -1)):
        s.add(f'<g transform="translate({x} {y}) scale({a} {b})"><path d="M0 46V24A24 24 0 0 1 24 0H46Q40 22 30 30T0 46Z" '
              f'fill="url(#metal)"/><circle cx="18" cy="18" r="3.5" fill="#55606c"/></g>')
    s.rect(52, 36, 856, 56, "#0e1216", 6, 'stroke="#5b6673" stroke-width="1.5"')
    for i, (x, skill) in enumerate(((78, "Search + RAG"), (251, "Fine-tuning"), (408, "Compression"),
                                    (579, "Forecasting"), (739, "Web apps"))):
        s.circle(x, 64, 11, "url(#metal)")
        s.circle(x, 64, 6, "#2b323b")
        s.add(f'<g class="up" style="transform-origin:{x}px 64px;animation-delay:{1.5 + .12 * i:.2f}s">'
              f'<path d="M{x - 2.5} 64L{x - 4} 46a4 4 0 0 1 8 0L{x + 2.5} 64Z" fill="#eef1f4"/></g>')
        s.text(x + 19, 73, skill, 25, PAPER, "bold")
    s.circle(878, 64, 14, "#39424d")
    s.circle(878, 64, 10.5, "#5a3a08")
    s.add('<g class="lamp">')
    s.circle(878, 64, 24, LIT, 'opacity=".22"')
    s.circle(878, 64, 10.5, "url(#lamp)")
    s.add("</g>")
    s.rect(46, 104, 868, 164, "#f4f6f8", 8)
    s.rect(50, 108, 860, 156, "#d3d9df", 5)
    s.rect(50, 108, 860, 156, "url(#weave)", 5)
    s.text(77, 206, "Isaac Goldin", 124, "#8b96a2", "logo")
    s.text(74, 203, "Isaac Goldin", 124, INK, "logo", attrs=f'stroke="{INK}" stroke-width="14"')
    s.text(80, 248, "I build AI systems and measure what works.", 34, INK, "bold")
    s.rect(716, 128, 168, 62, "url(#metal)", 5, 'stroke="#6b7683" stroke-width="1"')
    for x in (725, 875):
        for y in (137, 181):
            s.circle(x, y, 2.6, "#55606c")
    s.text(800, 156, "DATA SCIENCE", 23, INK, "bold", "middle")
    s.text(800, 179, "Rutgers–New Brunswick", 18, INK, "text", "middle", fit=134)
    s.motion.append("@keyframes pulse{from{opacity:1;stroke-dashoffset:40}to{opacity:1;stroke-dashoffset:-100}}"
                    "@keyframes lamp{0%{opacity:0}30%{opacity:.8}45%{opacity:.25}}"
                    "@keyframes up{from{transform:scaleY(-1)}}"
                    ".pulse{animation:pulse .3s linear}.lamp{animation:lamp .7s 1.45s both}"
                    ".up{animation:up .12s both}")
    s.save("amp")


def main():
    """Baselines and results come from each project's README and saved data on January 1, 2027."""
    amp()
    pedal("pedal-handbook-rag", "Handbook RAG. Search finds the right text for 27 of 31 practice questions, up from 23.",
          "#1f8a63", "#125740", PAPER, 5,
          lambda s, t: dial(s, 160, 126, 90, 31, 23, 27, "FOUND", t),
          "74% > 87%", "of searches find the right text", "Handbook RAG",
          lambda s: [f"M{L} {Y}Q9 {Y} 9 {Y - 16}V0", FROM_RIGHT])
    pedal("pedal-distillation", "On-policy distillation. Right answers rose from 9 to 18 of 64. Cut-off answers rose from 0 to 21.",
          "#2f63d6", "#1b3c8c", PAPER, 4,
          twin, None, "more right, but more cut off", "Distillation", lambda s: [FROM_RIGHT, TO_LEFT])
    pedal("pedal-weight-editing", "Qwen weight editing. Right answers rose from 1 to 10 of 16 without retraining.",
          "#f5862a", "#b9560d", INK, 3,
          lambda s, t: dial(s, 160, 126, 90, 16, 1, 10, "RIGHT", t),
          "1 > 10", "of 16 right, with no retraining", "Weight Editing",
          lambda s: [TO_LEFT, f"M311 {H}V{Y + 16}Q311 {Y} {R} {Y}"])
    pedal("pedal-stockroom-stakes", "Stockroom Stakes. Simulated demand met rose from 72.9% to 82.8% on the same budget.",
          "#f7c43d", "#bd8a0c", INK, 0,
          lambda s, t: dial(s, 160, 126, 90, 50, 72.9 / 2, 82.8 / 2, "FILLED", t),
          "73% > 83%", "of demand met, on the same budget", "Stockroom Stakes", loose_plug)
    pedal("pedal-compression", "Neural compression. A 1,055 KB model shrank to 139 KB. Test accuracy went from 98.13% to 98.08%.",
          "#cf3644", "#8a1c29", PAPER, 1,
          lambda s, t: dial(s, 160, 126, 90, 50, 50, 50 * 138.6 / 1054.7, "SIZE", t),
          "7.6× smaller", "98.08% accurate, down from 98.13%", "Compression", lambda s: [FROM_LEFT, TO_RIGHT])
    pedal("pedal-amp-modeler", "Neural Amp Modeler. An open pull request fills in ten trainer settings from one file.",
          "#dfe4e9", "#99a4b0", INK, 2, dips,
          "10 settings", "filled in from one file", "Neural Amp Modeler",
          lambda s: [FROM_LEFT, f"M{R} {Y}Q311 {Y} 311 {Y - 16}V0"])


if __name__ == "__main__":
    main()
