# Vocnu for developers

The source of [vocnu.github.io](https://vocnu.github.io/): how to use the parts of
[Vocnu](https://vocnu.com/) that work from a script.

- **Names library**: how the characters, places and terms of films, series, anime and YouTube
  channels are written in 38 languages. Open JSON under CC BY-SA 4.0, no token needed:
  `https://app.vocnu.com/api/v1/names`
- **Command line tool and MCP server**: [`vocnu` on npm](https://www.npmjs.com/package/vocnu),
  MIT licensed.

## Example

`examples/names_to_csv.py` saves a title's names as a CSV glossary. It needs Python 3 only.

```sh
python3 examples/names_to_csv.py "Tears of Steel" es > glossary.csv
```

The example is under the MIT license. The names data is under
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The Vocnu service itself is a
closed-source product with its own [terms](https://vocnu.com/terms).
