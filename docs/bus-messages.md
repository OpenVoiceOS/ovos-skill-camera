# Camera plugin and bus messages

<!-- agent-hint
covers: how the skill finds a camera, takes a picture, and which bus messages it uses
source: __init__.py
generated: no
verify: python3 docs/check_examples.py
see: voice-commands.md
-->

This page is for you if you connect a camera to the skill, or if the skill says that it cannot access the camera.

## Flow

The skill holds no camera code. It talks to a camera plugin over the message bus.

```mermaid
sequenceDiagram
    participant S as Camera skill
    participant P as Camera plugin
    S->>P: ovos.phal.camera.ping
    P->>S: ovos.phal.camera.pong
    S->>P: ovos.phal.camera.get (path)
    P->>P: saves the picture
```

| Message | Direction | When |
|---|---|---|
| `ovos.phal.camera.ping` | skill sends | When the skill loads, and before a picture or a camera check in a session with no earlier answer |
| `ovos.phal.camera.pong` | skill receives | A camera plugin is available for the session of this message |
| `ovos.phal.camera.get` | skill sends | To take a picture. The data holds `path`, the file to write |

## Find a camera

1. The skill keeps a list of the sessions that got an answer.
2. For a session that is not in the list, the skill sends a ping and waits up to 0.5 seconds for the answer.
3. With no answer, the skill says "I can't access the camera." and takes no picture.

The skill does not test a session in the list again.
If the camera stops after the first answer, the skill still says that a camera is available ([issue #114](https://github.com/OpenVoiceOS/ovos-skill-camera/issues/114)).

## Take a picture

The `path` in the request is the `pictures_folder` setting plus a file name from the date and time, in the form `YYYY-MM-DD_HH-MM-SS.jpg`.

After the request, the skill does these steps without a wait for the plugin:

1. It plays the shutter sound, if `play_sound` is `true`.
2. It asks the screen to show the file. The screen shows the picture only if the file exists at that moment on the device that runs the skill ([issue #113](https://github.com/OpenVoiceOS/ovos-skill-camera/issues/113)).
3. At random, it says "picture taken", "i like taking pictures" or nothing.

Steps 1 and 3 also occur when the plugin cannot save the file ([issue #113](https://github.com/OpenVoiceOS/ovos-skill-camera/issues/113)).

## The camera plugin

[ovos-PHAL-plugin-camera](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-camera) has these properties that affect the skill:

- When it cannot open a camera at the start, the PHAL service logs that the plugin failed to load. The plugin still answers the ping, so the skill says that a camera is available ([issue #26](https://github.com/OpenVoiceOS/ovos-PHAL-plugin-camera/issues/26)).
- It answers a request only when the session of the request is the session of its own bus connection.
- It expands `~` in the path and creates the folder.

Its README gives its settings, such as the camera to use.

---
[← Prev](voice-commands.md) · [Home](index.md)
