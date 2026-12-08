# Exit Interview (working title)

- **Status:** draft
- **Higgsfield model / mode:** not chosen yet
- **Format:** 16:9, 55–60 seconds, trailer
- **Tagline:** "Your feedback is very important to us."

## Idea

A call center phones people one minute before they die and collects feedback on the life they lived: how it went, what they would change, whether they would like to be reborn. Operators never know who they are calling — they just press a button. A young woman who is in love with her life joins as an intern, and her very first call rings her own phone.

The viewer should leave with one feeling: she has just called herself — and she knows what happens after the call.

## Visual language

- **Style:** handmade 3D papercraft. Characters are folded, faceted paper figures with flat paper-sticker eyes and mouths; every surface shows creases, wrinkles and paper grain. Shot like a miniature physical set with a real camera and shallow depth of field.
- **World:** crumpled dark green paper backdrop, visible in every location.
- **Office:** grey-blue paper furniture, cold teal light from a single fluorescent tube and from monitors, deep shadows.
- **Mia's life:** the same paper world, but built from warm saturated paper — yellow, coral, turquoise — under soft sunlight.
- **Main device:** Mia's yellow blazer and coral skirt are the only colors in the grey office. In the final shot the color starts draining out of her.
- **Death is never shown:** only headlights, a cut in the sound and a dropped phone. Stronger, and safe for moderation.
- **Faces:** mouths are flat paper shapes, so lip-sync is fragile. Dialogue is placed off-screen, over backs, hands and props wherever possible.

## Background life

Every wide shot of the office must feel inhabited. Each visible operator does something different, at a different moment; nobody is frozen and no two people move in sync.

Video models tend to leave background figures static, so every wide-shot prompt names three or four concrete background actions from this list:

- talks on a call, nodding slowly, then rubs his eyes
- types, stops, leans back in the chair and stretches
- drinks coffee and puts the cup down
- swivels slowly in the chair, staring at the ceiling
- nods off over the keyboard, then jolts awake
- ends a call, crosses a line off a paper list, presses the call key again
- gets up and carries a stack of paper across the room
- two coworkers chat by the wall, one gestures with a cup

The four operator sheets give the background its variety: `operator-4-sheet.png` is the hero of the opening scene, `operator-1-sheet.png`, `operator-2-sheet.png` and `operator-3-sheet.png` sit at the other desks.

## Sound

| Segment | Music and effects |
|---------|-------------------|
| 0–11 s  | Near silence: fluorescent hum, the operator's voice, a low pulse |
| 11–20 s | Office murmur fades in, the pulse grows, cuts off on the key press |
| 20–31 s | Hard contrast: a fast, bright beat under the life montage |
| 31–48 s | The beat is muffled, the heavy low pulse returns, keyboards tick |
| 48–56 s | Only the phone vibrating, then total silence |
| 56–60 s | A single hit on the title card |

## Characters

- **Mia (working name)** — intern, about 22. Long black paper hair, yellow blazer, coral skirt, brown paper briefcase, big curious eyes. Always in motion. Reference: `assets/characters/mia-sheet.png`.
- **Boss** — heavy bald man in a grey suit and tie, dark bags under half-closed eyes. Explains the job as if it were selling insurance. Reference: `assets/characters/boss-sheet.png`.
- **Operator** — a man of about 40 in a headset with a microphone, grey shirt, exhausted, speaks evenly and politely, as if from a script. Reference: `assets/characters/operator-4-sheet.png`.
- **Background operators** — three more tired men in headsets, each with his own build and habits. References: `assets/characters/operator-1-sheet.png`, `operator-2-sheet.png`, `operator-3-sheet.png`.
- **Caller** — a man of about 50 on an evening street. Sheet not made yet.

## Assets

Ready:

- `assets/characters/mia-sheet.png`
- `assets/characters/boss-sheet.png`
- `assets/locations/office-top-down.png`

To make:

- `assets/characters/` — operator sheet, caller sheet
- `assets/locations/` — office at eye level and from the floor, evening street, Mia's life locations (city street, cafe, rooftop, seashore)
- `assets/props/` — headset, desk phone with a "CALL" key, Mia's mobile phone

## Shared style block

Appended to the end of every prompt:

```
handmade 3D papercraft world, folded faceted paper figures with flat paper-cutout
eyes and mouths, visible creases, wrinkles and paper grain, crumpled dark green
paper backdrop, miniature physical set, macro photography, shallow depth of field,
subtle stop-motion feel
```

## Generation constraints

The model generates clips of at least 4 seconds. Every shot is therefore generated at 4 seconds or longer and trimmed to its edit length in the editor. Timecodes in the shot list are edit lengths, not generation lengths.

- For shots that run 2–3 seconds in the edit, the action must read in any 2-second window of the clip: one simple continuous motion, no setup and no ending.
- Pick the best window when trimming; the first and last frames of a generated clip are usually the weakest.
- A6 is two separate generations: the headlights and the phone on the asphalt.
- The title card is made in the editor, not generated.

| Shots | Clips | Edit length each | Generate each | Generated total |
|-------|-------|------------------|---------------|-----------------|
| A1, A3, A4 | 3 | 4 s | 4 s | 12 s |
| A2, A5 | 2 | 3 s | 4 s | 8 s |
| A6 (two clips) | 2 | 1 s | 4 s | 8 s |
| B1–B4 | 4 | 2 s | 4 s | 16 s |
| B5 | 1 | 3 s | 4 s | 4 s |
| C1, C3 | 2 | 3 s | 4 s | 8 s |
| C2 | 1 | 4 s | 4 s | 4 s |
| D1 | 1 | 3 s | 4 s | 4 s |
| D2, D3 | 2 | 2 s | 4 s | 8 s |
| E1–E4 | 4 | 2 s | 4 s | 16 s |
| **Total** | **22** | **56 s** | | **88 s** |

## Shots

### Part A. Cold open (0–20 s)

#### A1 — Operator from the floor (0–4 s)

- **Prompt:** `Extreme low angle from floor level, wide-angle lens. A tired paper operator in a headset with a microphone sits at a grey paper desk with a monitor and a desk phone, lit by a single cold pool of light from a fluorescent tube above. Everything around him is in total darkness.`
- **Camera:** slowly rises from the floor.
- **Line (operator):** "…and one last question. If you could live it all again — would you change anything?"
- **References:** `assets/locations/office-top-down.png`

#### A2 — Caller on the street (4–7 s)

- **Prompt:** `Evening paper city street, a paper man in his fifties walks along the sidewalk holding a phone to his ear, warm paper streetlights, he smiles thoughtfully.`
- **Camera:** medium shot, tracking alongside him.
- **Line (caller):** "I'd call my mother more often."

#### A3 — Camera keeps rising (7–11 s)

- **Prompt:** `Camera rises to the operator's eye level, seen over his shoulder. He types the answer on a paper keyboard without any emotion, cold monitor glow on his paper face, darkness around.`
- **Camera:** continues the rise from A1.
- **Line (operator):** "Noted. Thank you for your feedback."

#### A4 — The office is revealed (11–15 s)

- **Prompt:** `Camera rises above the operator into a top-down view and reveals a small dim call center: a cross-shaped cluster of four grey paper cubicles with monitors, keyboards and desk phones under one fluorescent tube. Tired paper operators in headsets sit at the desks, each busy with something different: one types and then leans back and stretches, one drinks coffee, one swivels slowly in his chair staring at the ceiling, one gets up and carries a stack of paper across the room. Two coworkers chat by the wall, one gestures with a cup. Cardboard boxes in the dark corners.`
- **Camera:** rise and pull back to a top-down wide shot matching the location reference.
- **Sound:** office murmur fades in.
- **References:** `assets/locations/office-top-down.png`

#### A5 — End of the call (15–18 s)

- **Prompt:** `Extreme close-up of a paper finger pressing a single key on a paper keyboard, cold teal light.`
- **Line (operator, off-screen):** "Good luck in your next life."
- **Line (caller, on the phone):** "My next wh—" — cut off by a click.

#### A6 — After the call (18–20 s)

- **Prompt:** `The paper man on the street lowers his phone, puzzled. Bright car headlights flood the frame from the side until it is completely white.` Then: `A paper phone lies on dark wet paper asphalt, screen glowing "Call ended", a paper leaf drifts past.`
- **Sound:** the music cuts off on the key press, one second of silence.
- **Notes:** the impact itself is never in frame.

### Part B. Mia's life (20–31 s)

Fast montage, about two seconds per shot, all in warm saturated paper. Reference for every shot: `assets/characters/mia-sheet.png`.

#### B1 — Bicycle (20–22 s)

- **Prompt:** `A paper young woman with long black paper hair, yellow blazer and coral skirt rides a paper bicycle fast through a sunny colorful paper city, hair strips flying, smiling wide.`

#### B2 — Friends (22–24 s)

- **Prompt:** `The same paper young woman laughing with paper friends at a crowded cafe table, paper cups, colorful paper confetti in the air.`

#### B3 — Rooftop (24–26 s)

- **Prompt:** `She dances on a paper rooftop at sunset under paper string lights, a paper city skyline behind her.`

#### B4 — Sea (26–28 s)

- **Prompt:** `She runs into a sea made of layered turquoise paper waves at dawn with her arms wide open.`

#### B5 — Voice message (28–31 s)

- **Prompt:** `She walks down a bright paper street holding her phone in front of her, recording a voice message, beaming, brown paper briefcase swinging in her other hand.`
- **Line (Mia):** "I got the internship! I have no idea what they actually do!"

### Part C. First day (31–41 s)

#### C1 — The door (31–34 s)

- **Prompt:** `A paper door opens into the dark grey-green call center. The paper young woman in the yellow blazer and coral skirt steps in with her brown briefcase — the only colored figure in a monochrome paper world, lit by cold teal fluorescent light. In the foreground the office goes on living: one operator talks on a call and nods, another nods off over his keyboard and jolts awake, a third walks past with a stack of paper. Nobody notices her.`
- **Sound:** the beat is muffled, as if a door closed on it.
- **References:** `assets/characters/mia-sheet.png`

#### C2 — Walking with the boss (34–38 s)

- **Prompt:** `She walks past the paper cubicles next to a heavy bald paper boss in a grey suit and tie, who gestures lazily at the operators. Tracking shot from behind them. The operators they pass are all doing different things: one ends a call and crosses a line off a paper list, one rubs his eyes, one drinks coffee, one swivels in his chair.`
- **Line (boss):** "It's simple. We call. We ask how their life went. We write it down."
- **Line (Mia):** "And then?"
- **References:** `assets/characters/mia-sheet.png`, `assets/characters/boss-sheet.png`

#### C3 — Operators' faces (38–41 s)

- **Prompt:** `Slow pan across exhausted grey paper operators in headsets staring at their monitors, dark bags under their eyes. Each is caught in his own small motion: one types, one yawns, one stirs a paper cup. One of them glances at the camera and looks away.`
- **Line (boss, off-screen):** "Then — the next call."

### Part D. The button (41–48 s)

#### D1 — Texting (41–44 s)

- **Prompt:** `She sits down at an empty grey paper cubicle and quickly types on her mobile phone, smiling. Her brown paper briefcase stands on the desk next to a paper desk phone.`
- **Text on her phone screen:** "day one. everyone here looks like a zombie 😅"

#### D2 — Headset (44–46 s)

- **Prompt:** `She drops her mobile phone into the briefcase, puts on a paper headset and looks down at the desk phone with one large key labeled "CALL".`

#### D3 — The press (46–48 s)

- **Prompt:** `Extreme close-up: her paper finger presses the large "CALL" key on the paper desk phone, the key lights up.`
- **Sound:** a dial tone in the headset.

### Part E. The call (48–56 s)

#### E1 — Vibration (48–50 s)

- **Prompt:** `Close-up of her brown paper briefcase on the grey desk. Something inside starts vibrating, the briefcase trembles and slides slightly across the paper surface.`
- **Sound:** the music disappears, only the vibration remains.

#### E2 — Unknown (50–52 s)

- **Prompt:** `She takes her mobile phone out of the briefcase. The screen shows an incoming call from "Unknown". Her paper smile is gone.`

#### E3 — Silence (52–54 s)

- **Prompt:** `She slowly raises the mobile phone to her ear while still wearing the headset. Close-up on her face, the dark office behind her out of focus.`
- **Sound:** total silence.

#### E4 — Her own voice (54–56 s)

- **Prompt:** `Extreme close-up of her big paper eyes widening in realization. The yellow of her blazer slowly fades to grey.`
- **Line (Mia, into the mobile):** "Hello?.."
- **Sound:** in the headset, a beat later, her own voice: "Hello?.."

### Part F. Title card (56–60 s)

- Hard cut to black on her inhale.
- The title in white paper letters on black, a single hit in the music.
- Below it, the tagline: "Your feedback is very important to us."

## Open questions

- Title: "Exit Interview" is a working option.
- Heroine's name: "Mia" is a working option.
- Higgsfield model: defines the maximum clip length and how dialogue and lip-sync are produced.

## Results

None yet.
