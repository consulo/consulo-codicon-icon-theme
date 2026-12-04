#!/usr/bin/env python3
"""
Writes the icons of the theme from the Codicons: every line of mapping.txt names a Consulo icon and its Codicon, and the
Codicon is written in place of that icon for both libraries - in the colour Visual Studio Code draws icons with, or the
one the line gives, since a Codicon paints with currentColor - with its name in the data-codicon attribute of the root element.

Usage: generate.py <path to a clone of https://github.com/microsoft/vscode-codicons>
"""
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TARGET = os.path.join(ROOT, 'plugin', 'src', 'main', 'resources', 'ICON-LIB')
LIBRARIES = {'codicon_light': '#424242', 'codicon_dark': '#C5C5C5'}


def main():
    codicons = sys.argv[1]
    icons = os.path.join(codicons, 'src', 'icons')
    with open(os.path.join(codicons, 'src', 'template', 'mapping.json')) as file:
        aliases = json.load(file).values()

    def source(name):
        for names in aliases:
            if name in names:
                for candidate in names:
                    path = os.path.join(icons, candidate + '.svg')
                    if os.path.exists(path):
                        return path
        path = os.path.join(icons, name + '.svg')
        return path if os.path.exists(path) else None

    for library in LIBRARIES:
        shutil.rmtree(os.path.join(TARGET, library), ignore_errors=True)

    count = 0
    with open(os.path.join(ROOT, 'scripts', 'mapping.txt')) as file:
        for line in file:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            parts = line.split()
            group, path, codicon = parts[:3]
            colors = dict(zip(LIBRARIES, parts[3:5])) if len(parts) >= 5 else LIBRARIES
            # an icon no Codicon stands for: a picture of its own for each library, drawn as it is
            extra = codicon[len('extra:'):] if codicon.startswith('extra:') else None
            svg_path = None if extra else source(codicon)
            if not extra and svg_path is None:
                sys.exit('No Codicon ' + codicon)
            svg = ''
            if svg_path:
                with open(svg_path) as svg_file:
                    svg = svg_file.read().strip()
            for library in LIBRARIES:
                color = colors[library]
                if extra:
                    suffix = '_dark' if library.endswith('_dark') else '_light'
                    with open(os.path.join(ROOT, 'scripts', 'extra', extra + suffix + '.svg')) as extra_file:
                        text = extra_file.read().strip()
                else:
                    text = svg.replace('fill="currentColor"', 'fill="' + color + '"')
                    text = re.sub(r'<svg\b', '<svg data-codicon="' + codicon + '"', text, count=1)
                target = os.path.join(TARGET, library, group, path + '.svg')
                os.makedirs(os.path.dirname(target), exist_ok=True)
                with open(target, 'w') as out:
                    out.write(text + '\n')
            count += 1
    print('icons:', count)


if __name__ == '__main__':
    main()
