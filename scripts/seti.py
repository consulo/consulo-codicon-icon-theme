#!/usr/bin/env python3
"""
Writes the file icons of Visual Studio Code - the glyphs of the Seti font of its "Seti" file icon theme - as the pictures
scripts/extra/<name>_dark.svg and <name>_light.svg, in the colours the theme draws each of them with in a dark and in a
light theme. Every line of seti.txt names a picture and the icon definition of the theme it is made of.

Usage: seti.py <path to the icons folder of the theme-seti extension of Visual Studio Code>
       (extensions/theme-seti/icons of an installation, or of https://github.com/microsoft/vscode)

Needs fontTools (pip install fonttools, or the python-fonttools package of the distribution).
"""
import json
import os
import sys

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXTRA = os.path.join(ROOT, 'scripts', 'extra')


def picture(font, character, color):
    glyph_name = font.getBestCmap()[character]
    glyph_set = font.getGlyphSet()

    bounds = BoundsPen(glyph_set)
    glyph_set[glyph_name].draw(bounds)
    x_min, y_min, x_max, y_max = bounds.bounds

    path = SVGPathPen(glyph_set)
    glyph_set[glyph_name].draw(path)

    # a square around the glyph, its centre in the middle, flipped: the font counts upwards, a picture downwards
    size = max(x_max - x_min, y_max - y_min)
    left = (x_min + x_max) / 2 - size / 2
    top = -((y_min + y_max) / 2 + size / 2)
    view_box = ' '.join('%g' % value for value in (left, top, size, size))
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="' + view_box + '">'
            + '<path fill="' + color.upper() + '" transform="scale(1,-1)" d="' + path.getCommands() + '"/></svg>')


def main():
    icons = sys.argv[1]
    font = TTFont(os.path.join(icons, 'seti.woff'))
    with open(os.path.join(icons, 'vs-seti-icon-theme.json')) as file:
        definitions = json.load(file)['iconDefinitions']

    count = 0
    with open(os.path.join(ROOT, 'scripts', 'seti.txt')) as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            name, definition = line.split()
            # the definition for a light theme is the one of the same name with the _light suffix
            for suffix, key in (('_dark', definition), ('_light', definition + '_light')):
                icon = definitions[key]
                character = int(icon['fontCharacter'].lstrip('\\'), 16)
                with open(os.path.join(EXTRA, name + suffix + '.svg'), 'w') as out:
                    out.write(picture(font, character, icon['fontColor']) + '\n')
            count += 1
    print('pictures:', count)


if __name__ == '__main__':
    main()
