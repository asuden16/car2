# -*- coding: utf-8 -*-
"""Convert registered_vehicle_maintenance_workshops.csv to JSON for fast loading."""
import csv
import json
import os

# CSV in project root, JSON in car/
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(BASE, 'registered_vehicle_maintenance_workshops.csv')
JSON_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'workshops.json')


def col(row, key):
    return (row.get(key) or '').strip()


def build_workshop(row):
    return {
        'reg': col(row, 'Registration Number'),
        'name': col(row, 'Name of Company (Traditional Chinese)') or col(row, 'Name of Company (English)'),
        'area': col(row, 'Area (Traditional Chinese)') or col(row, 'Area (English)'),
        'district': col(row, 'District (Traditional Chinese)') or col(row, 'District (English)'),
        'address': col(row, 'Business Address (Traditional Chinese)') or col(row, 'Business Address (English)'),
        'tel': col(row, 'Telephone Number'),
        'vehicles': col(row, 'Types of Vehicles Serviced (Traditional Chinese)') or col(row, 'Types of Vehicles Serviced (English)'),
        'services': col(row, 'Types of Services Provided by the Workshop (Traditional Chinese)') or col(row, 'Types of Services Provided by the Workshop (English)'),
        'hours': col(row, 'Opening Hours'),
        'lat': col(row, 'Latitude'),
        'lng': col(row, 'Longitude'),
        'expiry': col(row, 'Expiry Date'),
    }


def main():
    workshops = []
    with open(CSV_PATH, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            w = build_workshop(row)
            if w['name']:
                workshops.append(w)

    # Compact JSON (no indent) for faster parse; use indent=2 for readability during dev
    with open(JSON_PATH, 'w', encoding='utf-8') as f:
        json.dump(workshops, f, ensure_ascii=False)

    print(f'Wrote {len(workshops)} workshops to car/workshops.json')


if __name__ == '__main__':
    main()
