# Emoji Picker

A small, public collection of Unicode characters and emoji data in JSON format.

## Repository contents

- `emojis.json`: a flat JSON array of strings.
- `emojis_categorized.json`: a JSON object mapping category names to arrays of strings.
- `scripts/validate_emoji_data.py`: a standard library validation and quality report tool.

The datasets include emoji, symbols, letters, punctuation, and some empty strings. They are **not** a curated Unicode emoji only list. Category names and dataset contents are preserved as supplied.

## Browser interface

Open `index.html` through a local web server, for example run `python -m http.server 8000` in the repository directory and visit `http://localhost:8000`. The page lets visitors filter categories, search characters, and copy a selection. You can also publish the root directory through GitHub Pages in repository Settings > Pages.

## Usage

No installation or third party dependencies are required to read the JSON files.

Python example:

```python
import json
from pathlib import Path

data = json.loads(Path("emojis_categorized.json").read_text(encoding="utf-8"))
for category, values in data.items():
    print(category, len(values))
```

To validate the files and print data quality statistics:

```bash
python scripts/validate_emoji_data.py
```

The validator checks JSON structure and reports empty strings, repeated entries, and differences between the flat and categorized collections. It does not silently modify data.

## Contributing

Bug reports, documentation improvements, data corrections, and pull requests are welcome. Please explain the source and licensing of any added data. See `CONTRIBUTING.md`.

## Licensing and data provenance

The original documentation and validation script added by the maintainer are offered under the MIT License (see `LICENSE`). **The copyright and licensing status of the preexisting Unicode character datasets has not been verified.** The MIT license must not be interpreted as a claim of ownership of third party data, glyph artwork, fonts, or trademarks.

Unicode characters and emoji rendering may depend on the user's platform and fonts. Before redistributing datasets in another project, independently verify applicable rights and attribution requirements.

## Maintainer

[DesertWolf420](https://github.com/DesertWolf420)
