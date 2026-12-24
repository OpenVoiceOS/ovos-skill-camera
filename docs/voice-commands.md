# Voice commands

<!-- agent-hint
covers: the intents, the sentences for each language, and the countdown
source: __init__.py, locale/
generated: no
verify: python3 docs/check_examples.py
see: bus-messages.md
-->

This page tells you what to say to the skill in each language, and what the skill does.

## Intents

Say "take a picture". The skill says "say cheese", takes the picture and plays a shutter sound.

| Intent file | What the skill does | en-US example |
|---|---|---|
| `take_picture.intent` | Takes a picture, after a countdown if you ask for one | "snap a selfie" |
| `have_camera.intent` | Says if a camera plugin has answered in the session | "is my webcam working" |
| `picture_location.intent` | Says the pictures folder | "where do my pictures go" |

The skill speaks "picture taken" or "i like taking pictures" after some pictures only. It picks at random.

## Countdown

Say "take a picture in five seconds". The skill says "say cheese", then speaks 5, 4, 3, 2 and 1, then takes the picture.

1. The skill reads the number from the `{countdown}` part of the sentence.
2. When that part holds two numbers, the skill uses the first one. "photo in two or three seconds" counts from 2.
3. When the sentence gives no number, the `countdown` setting decides. When it is `true`, the skill counts from 3. When it is unset, the skill does not count.

The countdown has no timer. The skill speaks each number in turn, so the delay depends on the speed of the speech.
The screen shows each number too, when the device has one.

## Languages

Use a sentence from the table. In the "With a countdown" column, say a number where the line shows `{countdown}`.
A dash shows that the language has no sentence with a countdown. In that language, use the `countdown` setting.

| Language | Take a picture | With a countdown | Check the camera | Ask for the folder |
|---|---|---|---|---|
| pt-PT | tira uma foto | — | tem uma câmara | onde vao as fotos |
| pt-BR | tire uma foto | foto em {countdown} segundos | você tem uma câmera | para onde vão as minhas fotos |
| es-CO | toma una foto | — | ¿Tienes una cámara? | donde se guardan las fotos |
| fr-FR | prendre une photo | prends une photo avec un compte à rebours de {countdown} secondes | est-ce que la caméra fonctionne | où sont mes photos |
| it-IT | scatta una foto | — | hai una fotocamera | dove vanno le foto |
| de-DE | mach ein Foto | mach ein Foto in {countdown} Sekunden | hast du eine Kamera | wo finde ich meine Bilder |
| nl-NL | maak een foto | foto in {countdown} seconden | werkt de camera | waar gaan mijn foto's naartoe |
| da-DK | tag et billede | billede om {countdown} sekunder | har du et kamera | hvor er mine billeder gemt |
| kab | ṭṭef tawlaft | tawlaft deg {countdown} n tesdatin | tesɛiḍ takamiṛat | ɣer anda tteddunt tiwlafin-iw |
| hi-IN | not supported | not supported | not supported | not supported |
| bn-IN | not supported | not supported | not supported | not supported |
| mwr | not supported | not supported | not supported | not supported |
| ca-ES | fes una foto | — | tens càmera? | on van les fotos |
| en-US | take a picture | picture in {countdown} seconds | is the camera working | where do my pictures go |
| es-ES | haz una foto | haz una foto en {countdown} segundos | ¿Tienes una cámara? | donde van las fotos |
| eu-ES | atera argazki bat | argazkia {countdown} segundotan | kamera bat baduzu | non gordetzen dira nire argazkiak |
| fa-IR | یه عکس بگیر | — | دوربین داری | عکس‌ها کجا میرن |
| gl-ES | tira unha foto | — | Tes unha cámara? | onde van as fotos |
| oc-FR | fai una fòto | fòto d'aicí a {countdown} segondas | la camèra fonciona | ont van las miás fòtos |
| pl-PL | zrób selfie | zdjęcie za {countdown} sekund | Czy masz kamerę | gdzie są moje zdjęcia |
| ru-RU | сфотографируй | фото через {countdown} секунд | У тебя есть камера? | Куда пойдут фотографии |
| sv-SE | ta en bild | bild om {countdown} sekunder | har du en kamera | var sparas bilderna |

The full set of sentences is in the `locale/<language>/*.intent` files.

---
[Home](index.md) · [Next →](bus-messages.md)
