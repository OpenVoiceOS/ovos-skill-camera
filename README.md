# Camera Skill

<!-- agent-hint
covers: what the skill does, install, what to say, and the settings
source: __init__.py, locale/en-US/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill takes pictures with a camera when you ask by voice.
It also tells you if a camera is available and where it saves the pictures.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-camera ovos-PHAL-plugin-camera
```

The `--prerelease=allow` flag is necessary for two reasons.
The stable release of the skill does not read a countdown from the sentence and does not answer where the pictures are.
The stable release of the plugin requires a plugin manager that is older than the one this skill requires.

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS.

The skill does not use the camera itself. A PHAL plugin on the message bus does that:

- [ovos-PHAL-plugin-camera](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-camera) takes the picture with OpenCV or libcamera.
- [ovos-PHAL-plugin-termux](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-termux) answers the same requests on Termux. PyPI has no release of it.

PHAL plugins run in the [ovos-PHAL](https://github.com/OpenVoiceOS/ovos-PHAL) service.
The skill needs no internet connection.

## What to say

| You say | Result | It answers |
|---|---|---|
| "take a picture" | The skill takes a picture. | "say cheese", and sometimes "picture taken" or "i like taking pictures" |
| "take a picture in five seconds" | The skill counts down from 5, then takes a picture. | "say cheese", then the numbers |
| "is the camera working" | The skill says if a camera plugin has answered in the session. | "My camera is ready to use.", "The camera is functioning correctly." or "Yes, a camera is available." |
| "where are my pictures saved" | The skill names the pictures folder. | "pictures are saved to ~/Pictures" |

When no camera plugin has answered in the session, a request for a picture or a camera check gets "I can't access the camera."

Other languages have their own sentences, for example "tira uma foto" (pt-PT), "mach ein Foto" (de-DE) and "prendre une photo" (fr-FR).
[Voice commands](docs/voice-commands.md) lists all languages.

## Settings

The settings file is `~/.config/mycroft/skills/ovos-skill-camera.openvoiceos/settings.json` with the default OpenVoiceOS folders.

| Key | Default | Effect |
|---|---|---|
| `play_sound` | `true` | The skill plays a sound when it takes a picture. |
| `camera_sound_path` | unset | The sound file to play. When the key is unset, the skill plays its own `camera.wav`. |
| `pictures_folder` | `~/Pictures` | The folder for the pictures, on the device that runs the camera plugin. |
| `countdown` | unset | When `true`, the skill counts down from 3 if the sentence gives no number. |

Give `camera_sound_path` as a full path. The skill does not expand `~` in this key.
When the file does not exist, the skill plays no sound.

```json
{
  "play_sound": true,
  "camera_sound_path": "/home/user/sounds/shutter.wav",
  "pictures_folder": "/home/user/Pictures",
  "countdown": true
}
```

## Documentation

| Page | What you get there |
|---|---|
| [Voice commands](docs/voice-commands.md) | The three intents, the sentences in each language, and the countdown |
| [Camera plugin and bus messages](docs/bus-messages.md) | How the skill finds a camera, takes a picture, and shows it |
| [PHAL plugins in the OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/phal/) | What PHAL is and how it loads hardware plugins such as the camera plugin |

## License

[Apache-2.0](LICENSE)
