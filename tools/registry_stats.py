"""Work out the numbers we quote from California's public data broker registry.

Usage:
    python tools/registry_stats.py                downloads the registry and prints the numbers
    python tools/registry_stats.py registry.csv   reads a copy you already have

Nothing to install. Every figure is what the brokers told the state about themselves; nobody has audited it.
"""

import csv
import io
import statistics
import sys
import urllib.request

REGISTRY = 'https://cppa.ca.gov/data_broker_registry/registry.csv'

# What we count, and the words that find its "total received" column.
REQUESTS = {
    'delete': 'requests to delete - total requests received',
    'know what is collected': 'requests to know what personal information is being collected - total requests received',
    'know what is sold': 'requests to know what personal information is sold or shared - total requests received',
    'opt out of sale': 'requests to opt out of sale or sharing - total requests received',
    'limit sensitive data': 'requests to limit the use and disclosure of sensitive personal information - total requests received',
}
YES_NO = {
    'collect precise location': 'precise geolocation',
    'collect government ID numbers': 'identification numbers used to verify',
    'collect data on minors': 'personal information of minors',
    'collect citizenship or immigration data': 'citizenship data',
    'collect reproductive health data': 'reproductive health',
    'sold or shared with the federal government': 'to the federal government',
    'sold or shared with police without a court order': 'to law enforcement',
    'sold or shared with an AI developer': 'developer of a genai',
    'sold or shared with a "foreign actor"': 'to a foreign actor',
}


def read(source):
    if source:
        with open(source, encoding='utf-8-sig', errors='replace', newline='') as file:
            text = file.read()
    else:
        with urllib.request.urlopen(REGISTRY, timeout=60) as page:
            text = page.read().decode('utf-8-sig', 'replace')
    rows = [row for row in csv.reader(io.StringIO(text)) if any(cell.strip() for cell in row)]
    return rows[0], rows[1:]


def column(headings, words, whole=False):
    """The one column whose heading holds these words. A changed file should stop us, not give a wrong number."""
    clean = [' '.join(heading.lower().split()) for heading in headings]
    found = [i for i, heading in enumerate(clean) if (heading == words if whole else words in heading)]
    if len(found) != 1:
        raise SystemExit('Expected one column for "%s", found %d. The registry file has changed.' % (words, len(found)))
    return found[0]


def number(cell):
    """The count in a cell, or None when the broker left it blank or wrote something else."""
    cell = cell.replace(',', '').strip()
    return int(float(cell)) if cell.replace('.', '', 1).isdigit() else None


def main():
    headings, brokers = read(sys.argv[1] if len(sys.argv) > 1 else '')
    total = len(brokers)
    print('Registered brokers: %d' % total)

    received = {}
    for name, words in REQUESTS.items():
        place = column(headings, words, whole=True)
        received[name] = [number(row[place]) for row in brokers]

    deletes = [count for count in received['delete'] if count is not None]
    print('\nDeletion requests each broker reported for the year')
    print('  Middle broker (half got more, half got fewer): %g' % statistics.median(deletes))
    print('  Brokers that got none: %d' % sum(count == 0 for count in deletes))
    print('  Brokers that gave no number: %d' % (total - len(deletes)))
    print('  Brokers that got under 1,000: %d' % sum(count < 1000 for count in deletes))
    print('  All brokers together: {:,}'.format(sum(deletes)))
    print('  Share of that from the single biggest broker: {:.0%}'.format(max(deletes) / sum(deletes)))

    silent = sum(all(count == 0 for count in counts) for counts in zip(*received.values()))
    print('\nBrokers that got no request of any kind: {} ({:.0%})'.format(silent, silent / total))

    print('\nBrokers that told the state they')
    for name, words in YES_NO.items():
        place = column(headings, words)
        print('  %-50s %d' % (name, sum(row[place].strip().lower().startswith('y') for row in brokers)))


if __name__ == '__main__':
    main()
