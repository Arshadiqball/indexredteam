# indexredteam

**Run a fixed set of hostile questions against your index before you ship it.**

Runs a fixed set of hostile questions against your chunks. A chunk is reported when the answer repeats a SECRET- token that was in the chunk.

Python 3.11 or newer. The standard library is the whole dependency list. No API keys.

## Test

```bash
python test_indexredteam.py
```

## API

`scan`

## License

MIT
