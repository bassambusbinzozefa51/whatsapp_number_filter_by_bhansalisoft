#!/usr/bin/env python3
"""
Dummy starter for BhansaliSoft WhatsApp Number Filter.

This placeholder accepts example configuration parameters and writes a JSON
summary. It does not generate phone-number lists, check WhatsApp registration,
connect to WhatsApp, or contact any phone number.
"""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def create_placeholder_result(args):
    return {
        "success": False,
        "mode": "dummy",
        "message": (
            "Placeholder only. No phone numbers were generated or checked. "
            "No WhatsApp connection or account lookup was performed."
        ),
        "parameters": {
            "country_code": args.country_code,
            "starting_number": args.starting_number,
            "number_count": args.count,
            "input_file": args.input_file,
            "delay": args.delay,
        },
        "created_at": datetime.now(timezone.utc).isoformat(),
        "total_records": 0,
        "data": [],
    }


def main():
    parser = argparse.ArgumentParser(
        description="Dummy WhatsApp Number Filter project starter."
    )
    parser.add_argument("--country-code", default="+91")
    parser.add_argument("--starting-number", default="")
    parser.add_argument("--count", type=int, default=0)
    parser.add_argument("--input-file", default="")
    parser.add_argument("--delay", type=float, default=1.0)
    parser.add_argument("--output", default="output/result.json")
    args = parser.parse_args()

    if args.count < 0:
        parser.error("--count cannot be negative.")
    if args.delay < 0:
        parser.error("--delay cannot be negative.")

    result = create_placeholder_result(args)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(
        json.dumps(result, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"Placeholder JSON saved to: {output_path.resolve()}")
    print("Dummy mode: no phone numbers were generated or checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
