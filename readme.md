# Python Unit Converter

A lightweight command-line unit converter built in Python using base-unit normalization. Supports length, mass, and temperature conversions with input validation and unit tests.

## Features
- **Length:** `m`, `km`, `cm`, `mm`, `mi`, `ft`, `in` (base: meter)
- **Mass:** `kg`, `g`, `mg`, `lb`, `oz` (base: kilogram)
- **Temperature:** `C`, `F`, `K` (base: kelvin, with absolute zero validation)
- **Category guards:** Raises a clear `ValueError` when converting between incompatible categories (e.g., `km` to `kg`).
- **Aliases:** Supports common shorthand like `c`, `f`, `k`, `lbs`, `meter`, and `meters`.

## Project Structure
```text
unit_converter/
├── converter.py       # Core conversion engine & unit registry
├── cli.py             # Argparse CLI entrypoint
├── test_converter.py  # pytest unit tests
├── README.md          # Project documentation
└── .gitignore         # Git ignore rules for Python/pytest artifacts
```
## Demo / Output

### CLI Conversions & Supported Units
![CLI conversions and supported units](assets/cli-output.png)

### Unit Tests
![pytest results](assets/pytest-output.png)