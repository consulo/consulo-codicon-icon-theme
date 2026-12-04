# Codicons Icon Theme

An icon theme of Consulo drawn with the [Codicons](https://github.com/microsoft/vscode-codicons) of Visual Studio Code:
the icons with a true equivalent among the Codicons are replaced, every other one stays the Consulo icon.

Each replaced icon names its Codicon in the `data-codicon` attribute of its root element. The Consulo language server
reads it, so a client such as Visual Studio Code draws that icon with its own Codicon and product icon theme.

The icons are generated from `scripts/mapping.txt` - one Consulo icon and its Codicon per line:

```
python3 scripts/generate.py <clone of microsoft/vscode-codicons>
```

The Codicons are (c) Microsoft, licensed under CC-BY-4.0 - see [NOTICE](NOTICE).
