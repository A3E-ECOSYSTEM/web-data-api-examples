"""Run one of the Actors in this repository and save the results as JSON or CSV.

    set APIFY_TOKEN=apify_api_...          (PowerShell: $env:APIFY_TOKEN="apify_api_...")
    python run_actor.py examples/youtube-transcript-scraper
    python run_actor.py examples/canadabuys-tender-notices --csv tenders.csv

Each example folder holds an input.json; edit it to change what is collected.
Uses the Python standard library only. Your token is in Apify Console under Settings > API & Integrations.
"""
import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request

OWNER = 'a3eautomatehub'


def run(actor, actor_input, token, timeout=300):
    """Start the Actor, wait for it to finish and return the dataset items."""
    url = f'https://api.apify.com/v2/acts/{OWNER}~{actor}/run-sync-get-dataset-items?timeout={timeout}'
    request = urllib.request.Request(
        url,
        data=json.dumps(actor_input).encode('utf-8'),
        method='POST',
        headers={'Authorization': f'Bearer {token}', 'Content-Type': 'application/json'},
    )
    with urllib.request.urlopen(request, timeout=timeout + 30) as response:
        return json.loads(response.read().decode('utf-8'))


def write_csv(path, items):
    columns = list(dict.fromkeys(key for item in items for key in item))
    with open(path, 'w', encoding='utf-8-sig', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for item in items:
            writer.writerow({
                key: json.dumps(value, ensure_ascii=False) if isinstance(value, (dict, list)) else value
                for key, value in item.items()
            })


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('example', help='example folder, e.g. examples/youtube-transcript-scraper')
    parser.add_argument('--csv', help='write results to this CSV file')
    parser.add_argument('--out', help='write results to this JSON file')
    args = parser.parse_args()

    token = os.environ.get('APIFY_TOKEN')
    if not token:
        sys.exit('Set the APIFY_TOKEN environment variable first.')

    folder = args.example.rstrip('/\\')
    with open(os.path.join(folder, 'input.json'), encoding='utf-8') as handle:
        actor_input = json.load(handle)

    try:
        items = run(os.path.basename(folder), actor_input, token)
    except urllib.error.HTTPError as error:
        sys.exit(f'Apify returned HTTP {error.code}: {error.read().decode("utf-8", "replace")[:600]}')

    if args.csv:
        write_csv(args.csv, items)
    if args.out:
        with open(args.out, 'w', encoding='utf-8') as handle:
            json.dump(items, handle, indent=2, ensure_ascii=False)
    if not args.csv and not args.out:
        sys.stdout.reconfigure(encoding='utf-8')
        print(json.dumps(items, indent=2, ensure_ascii=False))
    print(f'{len(items)} results', file=sys.stderr)


if __name__ == '__main__':
    main()
