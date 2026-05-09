import json
import sys
from collections import Counter


def counts(path):
    with open(path, encoding='utf-8') as handle:
        report = json.load(handle)
    return Counter(item['Severity'] for result in report.get('Results', []) or []
                   for item in result.get('Misconfigurations', []) or []
                   if item.get('Status') == 'FAIL')


if __name__ == '__main__':
    before, after = map(counts, sys.argv[1:])
    print('Severity     Before  After')
    for severity in ('CRITICAL', 'HIGH', 'MEDIUM', 'LOW', 'UNKNOWN'):
        print(f'{severity:12} {before[severity]:6} {after[severity]:6}')
