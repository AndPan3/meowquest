# meowquest

HTTP requests with cats corresponding to status codes.

```bash
pip install meowquest
```

## How does it work?

`meowquest.request()` → HTTP request → Status code → Cat kaomoji

ฅ^>⩊<^ฅ

## Should you use it?

I mean, if your project isn't that important... sure!

Okay after working on it, just use it for funsies!

## functions

Meowquest exposes 6 functions:

| Function name | Params | What it does |
|---|---|---|
| `request()` | `method`, `url`, `printcat=True`, `**kwargs` | Makes an HTTP request and returns the response and corresponding cat. |
| `get()` | `url`, `params=None`, `printcat=True`, `**kwargs` | Makes a GET request and returns the response and corresponding cat. |
| `printthecat()` | `code` | Prints and returns the cat corresponding to a status code. |
| `getthecat()` | `code` | Returns the corresponding cat without printing it. |
| `randomcat()` | None | Prints and returns a random cat. |
| `allcats()` | None | Summons every cat. |

Surely no hidden function!

## example

```python
import meowquest

response, cat = meowquest.get("https://httpbin.org/status/418")
```

Output:

```text
ฅ(=^･ω･^=)ฅ旦 | 418
```

I like tea

Love from CH - AndPan3