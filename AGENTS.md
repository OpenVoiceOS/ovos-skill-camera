# ovos-skill-camera

OpenVoiceOS skill that takes pictures by voice. A PHAL camera plugin does the capture; the skill talks to it over the message bus.

## Map

| Path | Content |
|---|---|
| `__init__.py` | `WebcamSkill(OVOSSkill)`: three intent handlers and the camera detection |
| `locale/<lang>/` | `.intent`, `.dialog` and `skill.json` files |
| `camera.wav` | Default shutter sound |
| `pyproject.toml` | Package data, dependencies, entry point `opm.skill`: `ovos-skill-camera.openvoiceos` |
| `version.py` | The release workflows write it. Do not edit it |
| `test/*.py` | Unit tests: countdown, pictures folder, intent phrasings |
| `test/end2end/` | ovoscope tests, golden and negative utterances |
| `docs/` | User pages; `docs/check_examples.py` compares their tables with the code |

## Setup and test

```bash
uv venv
uv pip install --python .venv/bin/python --prerelease=allow '.[test]'   # again after a code change
.venv/bin/pytest test/            # .github/workflows/build-tests.yml
.venv/bin/pytest test/end2end/    # .github/workflows/ovoscope.yml
ruff check .                      # .github/workflows/lint.yml
python3 docs/check_examples.py    # after a change to code, locale files or docs
```

## Rules

- Each locale folder with an `.intent` file has a `test/end2end/golden_utterances_<lang>.jsonl` file (`test_every_shipping_locale_has_a_golden_file`).
- At least 90 % of the routing checks of the golden and negative utterances must pass (`ovoscope_min_routing_rate` in `pyproject.toml`).
- The `en-US` locale must exist (`.github/workflows/skill-check.yml`, `fail_on_missing_en_us`).
- `.github/workflows/locale_check.yml` checks the locale files on each pull request.
- A change of a setting, a bus message, an intent or a language changes the matching table in `README.md` or `docs/`.
