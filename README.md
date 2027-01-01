<div align="center">

# WhatsApp Number Filter & Number Generator

**Python dummy project starter for the BhansaliSoft WhatsApp Number Filter desktop product.**

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-Dummy%20Starter-orange)
![Output](https://img.shields.io/badge/Output-JSON-brightgreen)

[WhatsApp Number Filter & Number Generator](https://bhansalisoft.com/product/What-number-filter?ref=git_bass)

</div>

## Overview

This repository provides a minimal Python project structure based on the
BhansaliSoft WhatsApp Number Filter & WhatsApp Number Generator product
description.

The supplied product page describes desktop software with number-list
generation, text-file import, WhatsApp browser-based filtering, and Excel/CSV
export features. It does not provide a public developer API, request schema,
authentication specification, or source code.

Therefore, `whatsapp_number_filter.py` is intentionally a **dummy starter**.
It accepts example configuration parameters and writes a JSON summary. It
does not generate phone-number lists, check whether numbers are registered
with WhatsApp, connect to WhatsApp, or contact any phone number.

### Features

- Accept country code, starting-number, quantity, input-file, and delay parameters.
- Write a formatted UTF-8 JSON placeholder file.
- Create the output directory when it does not exist.
- Run from the command line.
- Use only the Python standard library.
- Provide a starting structure for a future authorized integration.

## Requirements

- Python 3.9 or later
- No third-party packages are required for this dummy project

## Installation

Clone or download the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd bhansalisoft-whatsapp-number-filter
```

Create and activate a virtual environment (optional):

**Windows Command Prompt**

```cmd
python -m venv .venv
.venv\Scripts\activate
```

**Windows PowerShell**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

No external dependencies are currently needed.

## Usage

### Command-line usage

Run the dummy script with the default settings:

```bash
python whatsapp_number_filter.py
```

Pass a country code, starting-number value, quantity, and delay:

```bash
python whatsapp_number_filter.py \
  --country-code "+91" \
  --starting-number "9000000000" \
  --count 100 \
  --delay 2 \
  --output "output/result.json"
```

Provide an existing input file path as a configuration parameter:

```bash
python whatsapp_number_filter.py \
  --input-file "numbers.txt" \
  --delay 2 \
  --output "output/import_result.json"
```

The dummy script records these values in JSON. It does not read, generate,
validate, or transmit phone numbers.

### Command-line parameters

| Parameter | Required | Default | Description |
|---|---:|---|---|
| `--country-code` | No | `+91` | Country calling code recorded in the output |
| `--starting-number` | No | Empty | Starting-number value recorded in the output |
| `--count` | No | `0` | Requested quantity recorded in the output |
| `--input-file` | No | Empty | Input file path recorded in the output |
| `--delay` | No | `1.0` | Delay value recorded in the output |
| `--output` | No | `output/result.json` | JSON output file path |

## JSON output

The script creates a JSON file with a placeholder structure similar to:

```json
{
  "success": false,
  "mode": "dummy",
  "message": "Placeholder only. No phone numbers were generated or checked. No WhatsApp connection or account lookup was performed.",
  "parameters": {
    "country_code": "+91",
    "starting_number": "9000000000",
    "number_count": 100,
    "input_file": "",
    "delay": 2.0
  },
  "created_at": "UTC_TIMESTAMP",
  "total_records": 0,
  "data": []
}
```

`created_at` is populated with the UTC timestamp when the script runs.

## Return value

The command-line script writes the result to the requested JSON file and
prints its location. The JSON structure contains:

- `success`: `false` because this is a dummy implementation.
- `mode`: `dummy`.
- `message`: Explains that no number processing was performed.
- `parameters`: Values supplied through the command line.
- `created_at`: UTC creation timestamp.
- `total_records`: Always `0` in this starter.
- `data`: Empty array.

## How it works

1. Parse the supplied command-line parameters.
2. Validate that quantity and delay are not negative.
3. Build a placeholder result object.
4. Create the output directory if necessary.
5. Save the result as formatted JSON.

## Troubleshooting

**Python command not found**

Install Python 3.9 or later and ensure Python is available in the system PATH.

**Invalid quantity or delay**

The dummy script rejects negative values for `--count` and `--delay`.

**JSON file not found**

Check the path passed to `--output`. The script creates the parent output
directory automatically.

## Product functionality described by BhansaliSoft

The product page describes these desktop application features:

- Generate phone-number lists using a country code, starting number, and quantity.
- Import an existing phone-number list from a text file.
- Process numbers through the product's supported browser-based WhatsApp workflow.
- Configure a processing delay.
- Export processed results to Excel or CSV.

The desktop product's actual workflow and capabilities are separate from this
dummy Python starter.

## API and integration note

The supplied product description does not document a public API or Python SDK.
It also does not specify API endpoints, authentication headers, request
parameters, or a machine-readable response schema.

Obtain official developer documentation and authorization from BhansaliSoft
before implementing any real integration. Do not assume that the desktop
application's internal browser workflow is a supported public API.

## Responsible use

Phone numbers are personal data in many jurisdictions. Use any future number
processing only with appropriate authorization and a lawful basis. Do not use
generated or imported lists for unsolicited messaging, spam, harassment, or
circumvention of platform protections. Follow WhatsApp's applicable terms and
privacy requirements, and honour consent and opt-out requests.

## Product

[BhansaliSoft – WhatsApp Number Filter](https://bhansalisoft.com/product/What-number-filter)

## Support

For product licensing and support, refer to the product page and the seller's
official support channels. The product description lists:

`bhansalisoft781986@gmail.com`

## License

This repository contains a dummy project scaffold. The commercial desktop
software and its distribution rights remain subject to the license supplied
by BhansaliSoft.
