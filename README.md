# Competitor Monitoring

A competitor monitor for two snapshots you collected. It reports only the fields that changed.

Compare two snapshots of a public offer and list price, product, and message changes.

## Features

- Price, product, and message are compared.
- Unchanged snapshots return changed false.
- Each diff keeps the old and new value.
- A missing snapshot is rejected.

## Quick start

```bash
python competitor_monitoring.py
python test_competitor_monitoring.py
```

## Example

```python
from competitor_monitoring import changes
print(changes({'price':10,'product':'Meet','message':'Fast'}, {'price':12,'product':'Meet','message':'Fast'})['diffs'][0]['field'])
```

## How it fits together

Nothing is fetched. You pass the previous public offer and the new one. A field that is absent from both is ignored rather than treated as a change from empty to empty.

## Limits

This does not crawl a competitor site. Collect the public page yourself and pass the three fields.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
