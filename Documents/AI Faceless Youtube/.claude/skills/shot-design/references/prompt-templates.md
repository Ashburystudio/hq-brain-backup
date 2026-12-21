# Prompt templates (graphic-novel system)

Replace `[STYLE BLOCK]` with the bible's style block, word for word. Element placeholders are `<<<uuid>>>` (Higgsfield reference elements). Examples use invented values; real hex codes, characters and ids come from the bible.

## Keyframe — character beat

```
[STYLE BLOCK]. Medium shot, eye level. <<<char-chairman>>> sits at the head of a long boardroom table, leaning forward, hands flat on the table, brow in heavy shadow. Four generic board members, faces simplified, on both sides turn toward him. 1990s German boardroom: wood panelling, tall windows, a single water carafe. Cold grey afternoon light with one warm desk lamp. Accent colour on the chairman's tie. No text, no logos.
```

## Keyframe — establishing place

```
[STYLE BLOCK]. Extreme wide shot, slightly high angle. A stylized factory complex at dawn, long brick halls and a tall chimney, rows of identical simplified cars outside. Sky graded from deep blue to pale orange. Tiny worker silhouettes walking to the gate for scale. No text, no logos, no brand marks on cars or buildings.
```

## Keyframe — object / number beat (number added in edit)

```
[STYLE BLOCK]. Close-up, straight on. A vintage stock-ticker screen glowing green on a dark desk, its digits shown as blank glowing bars, a coffee cup knocked over beside it with a frozen splash. Dark room, screen is the only light. No readable text.
```

## Motion — image-to-video (pass to cinematic-video-director with: I2V, single shot, no sound, emotion, camera move)

```
Slow steady push-in from medium shot to medium close-up on the chairman. He lifts his head and his eyebrows rise slightly; the board members' heads turn toward the door in a gentle wave. Paper on the table flutters once. Keep the graphic-novel illustration style, no 3D render look, no photoreal faces, faces keep their character design, no new characters, no text. Duration 5 s.
```

## Motion — STILL shot (done in the edit, no generation)

Write only the move: `Edit move: slow push-in 100% → 110% over 5 s, centred on the ticker.` or `Edit move: parallax — foreground desk left 3%, background right 2%.`

## WOW sequence (example shape)

```
S097 MAP state-09: the 74% line snaps in, every short-seller node flashes red.
S098 ANIMATED: wide trading floor, hundreds of tiny trader silhouettes turn at once to a single giant screen; push-in.
S099 ANIMATED: the giant screen's bar chart shoots up off the top of the frame, camera tilts up to follow. Hold 2 s on the empty sky.
```

## Photoreal (rare, flagged DISCLOSE) — context block for image-prompter-2

```
Context: Episode about the 2008 VW short squeeze. Story beat: the morning after, quiet aftermath. Continuity: this is the only photoreal shot; it must match the episode's cold blue palette (#xxxxxx). Environment: an empty modern trading floor at dawn, no people, screens dark. Aspect 16:9. No people, no readable text, no logos.
```

## Negative list (append when the model accepts negatives)

`photorealistic faces, realistic skin, 3D render, text, letters, captions, watermark, logo, brand marks, extra limbs, distorted faces, cute or chibi proportions, flat cartoon style`
