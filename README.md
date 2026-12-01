# ODF Inspect

See what an OpenDocument file contains without opening an office suite.

<p align="center"><img src="assets/banner.svg" alt="ODF Inspect animated banner" width="100%"></p>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/Runtime-stdlib-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

ODT, ODS and ODP files are ZIP packages containing metadata, manifests, links and sometimes embedded objects. A quick inventory helps with document review, migration and privacy checks.

## Features

- Lists package members and uncompressed sizes.
- Reads mimetype and selected metadata fields.
- Counts external references and embedded objects.
- Reports encryption markers without extracting content.

## Run

```bash
python3 main.py report.odt
python3 main.py slides.odp --json
python3 -m unittest discover -s tests -v
```

## Limitations

This is a package inventory, not an office renderer or full ODF conformance checker. It does not extract embedded files or decrypt encrypted content. The package is read-only.

## Layout

```text
main.py  tests/test_main.py  assets/banner.svg  LICENSE
```

MIT License. See [LICENSE](LICENSE).

More tools: [error404dt.ir](https://error404dt.ir).
