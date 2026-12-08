# Exit Interview (working title)

- **Status:** draft
- **Higgsfield model / mode:** not chosen yet
- **Format:** 16:9, 58 seconds, trailer: 10 generated scenes and a title card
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
| 0–17 s  | Near silence: fluorescent hum, the operator's voice, a low pulse. Office murmur fades in during the reveal; everything cuts off on the key press |
| 17–21 s | Silence, then one low hit on the phone on the asphalt |
| 21–30 s | Hard contrast: a fast, bright beat under Mia's life |
| 30–43 s | The beat is muffled as the door closes; the heavy low pulse returns, keyboards tick |
| 43–54 s | Only the phone vibrating, then total silence |
| 54–58 s | A single hit on the title card |

## Characters

- **Mia (working name)** — intern, about 22. Long black paper hair, yellow blazer, coral skirt, brown paper briefcase, big curious eyes. Always in motion. Reference: `assets/characters/mia-sheet.png`.
- **Boss** — heavy bald man in a grey suit and tie, dark bags under half-closed eyes. Explains the job as if it were selling insurance. Reference: `assets/characters/boss-sheet.png`.
- **Operator** — a man of about 40 in a headset with a microphone, grey shirt, exhausted, speaks evenly and politely, as if from a script. Reference: `assets/characters/operator-4-sheet.png`.
- **Background operators** — three more tired men in headsets, each with his own build and habits. References: `assets/characters/operator-1-sheet.png`, `operator-2-sheet.png`, `operator-3-sheet.png`.
- **Caller** — a man of about 50 on an evening street. Sheet not made yet.

## Assets

All references are ready; no separate location or prop images are needed. Each scene is generated from these:

- `assets/characters/mia-sheet.png`
- `assets/characters/boss-sheet.png`
- `assets/characters/operator-4-sheet.png` — hero operator
- `assets/characters/operator-1-sheet.png`, `operator-2-sheet.png`, `operator-3-sheet.png` — background operators
- `assets/characters/caller-sheet.png`
- `assets/locations/office-top-down.png`

## Shared style block

Appended to the end of every prompt:

```
handmade 3D papercraft world, folded faceted paper figures with flat paper-cutout
eyes and mouths, visible creases, wrinkles and paper grain, crumpled dark green
paper backdrop, miniature physical set, macro photography, shallow depth of field,
subtle stop-motion feel
```

## Generation constraints

- The model generates clips of at least 4 seconds, so no scene is shorter than that and nothing depends on trimming a clip down to a couple of seconds.
- At most 10 generated scenes. The title card is made in the editor.
- The headlight flash at the start of scene 4 is a white fade added in the editor.

## Sequence

| # | Scene | Length | Runs |
|---|-------|--------|------|
| 1 | The operator, from the floor | 6 s | 0–6 s |
| 2 | The caller on the street | 4 s | 6–10 s |
| 3 | The office is revealed, the call ends | 7 s | 10–17 s |
| 4 | The phone on the asphalt | 4 s | 17–21 s |
| 5 | Mia's life: the bicycle | 4 s | 21–25 s |
| 6 | Mia's life: the rooftop | 5 s | 25–30 s |
| 7 | First day: the door and the boss | 7 s | 30–37 s |
| 8 | The CALL key | 6 s | 37–43 s |
| 9 | Unknown | 5 s | 43–48 s |
| 10 | Her own voice | 6 s | 48–54 s |
| — | Title card | 4 s | 54–58 s |

## Scenes

### 1. The operator, from the floor (6 s)

- **What happens:** We start on the floor of a dark room. One operator at his desk in a single pool of light, talking into his headset. The camera slowly rises from the floor to the level of his face. Nothing else is visible.
- **Camera:** extreme low angle, wide-angle lens, slow continuous rise.
- **Line (operator):** "…and one last question. If you could live it all again — would you change anything?"
- **References:** `operator-4-sheet.png`, `office-top-down.png`
- **Prompt:** `Extreme low angle from floor level, wide-angle lens. A tired paper call-center operator in a headset with a microphone sits at a grey paper desk with a monitor and a desk phone, lit by a single cold pool of light from a fluorescent tube above; everything around him is in total darkness. He speaks quietly into the microphone, barely moving. The camera rises slowly and steadily from the floor to the level of his face.`

### 2. The caller on the street (4 s)

- **What happens:** The man on the other end of the line. He walks down an evening street with the phone at his ear, thinks for a second and answers with a small smile.
- **Camera:** medium shot, tracking alongside him.
- **Line (caller):** "I'd call my mother more often."
- **References:** `caller-sheet.png`
- **Prompt:** `Evening paper city street with warm paper streetlights. A kind-looking paper man in his fifties in a brown overcoat and a mustard scarf walks along the sidewalk holding a phone to his ear. He looks up, thinks for a moment and smiles as he answers. Medium shot, the camera tracks alongside him. Behind him other paper passers-by walk in both directions, a paper bus passes on the road.`

### 3. The office is revealed, the call ends (7 s)

- **What happens:** Back to the operator. He types the answer and thanks the caller. The camera lifts off him and rises to the ceiling: the lights come up and we see the whole office — clusters of desks, tired operators, each busy with something of his own. On the last line he presses a key.
- **Camera:** from his eye level, rise and pull back to a top-down wide shot.
- **Line (operator):** "Noted. Thank you for your feedback. Good luck in your next life."
- **Sound:** office murmur fades in; everything cuts off on the key press.
- **References:** `operator-4-sheet.png`, `operator-1-sheet.png`, `operator-2-sheet.png`, `operator-3-sheet.png`, `office-top-down.png`
- **Prompt:** `A tired paper operator in a headset types on a paper keyboard, cold monitor glow on his face. The camera rises away from him to a top-down view as fluorescent tubes flicker on and reveal a dim call center: cross-shaped clusters of grey paper cubicles with monitors, keyboards and desk phones. Tired paper operators in headsets sit at the desks, each doing something different: one types and then leans back and stretches, one drinks coffee, one swivels slowly in his chair staring at the ceiling, one gets up and carries a stack of paper across the room, two chat by the wall. In the center the first operator presses a single key.`

### 4. The phone on the asphalt (4 s)

- **What happens:** White light fills the frame and fades. A phone lies on the wet road, screen still glowing. A leaf drifts past. We never see what happened to the man.
- **Camera:** top-down close-up, very slow push in.
- **Sound:** silence, one low hit.
- **References:** `caller-sheet.png` (palette of the street scene)
- **Prompt:** `Top-down close-up of a small black paper mobile phone lying on dark wet paper asphalt at night, a thin crack across its glowing screen, which shows the words "Call ended". Warm orange streetlight, a small paper leaf drifts slowly across the frame, the screen flickers once and goes dark. Very slow push in. No people.`

### 5. Mia's life: the bicycle (4 s)

- **What happens:** Hard cut into color and speed. Mia races through a sunny city on a bicycle, laughing, hair flying.
- **Camera:** tracking alongside her, slightly ahead.
- **Sound:** the beat kicks in.
- **References:** `mia-sheet.png`
- **Prompt:** `A paper young woman with long black paper hair, a yellow blazer and a coral skirt rides a paper bicycle fast through a sunny, colorful paper city, hair strips flying behind her, laughing. Vivid warm paper colors: yellow, coral, turquoise. The camera tracks alongside her. Paper pedestrians turn their heads, paper pigeons scatter, a paper dog runs after the bicycle for a moment.`

### 6. Mia's life: the rooftop (5 s)

- **What happens:** Sunset, a rooftop with string lights, her friends dancing around her. She holds her phone up to record a message and shouts the news.
- **Camera:** low angle, slow orbit around her.
- **Line (Mia):** "I got the internship! I have no idea what they actually do!"
- **References:** `mia-sheet.png`
- **Prompt:** `Sunset on a paper rooftop under strings of glowing paper lights, a paper city skyline behind. The paper young woman in the yellow blazer and coral skirt dances among her paper friends, then holds her phone up in front of her and shouts happily into it. Around her every friend does something different: one dances with arms raised, one pours a drink into a paper cup, two laugh together, one waves at the phone. Low angle, the camera slowly orbits her. Orange, coral and pink paper sky.`

### 7. First day: the door and the boss (7 s)

- **What happens:** The music is cut off by a closing door. Mia stands in the grey office — the only color in it. The boss walks her past the cubicles and explains the job as if it were selling insurance. Around them the office goes on living; nobody looks up.
- **Camera:** starts on the door as she enters, then tracks behind the two of them along the desks.
- **Line (boss):** "It's simple. We call. We ask how their life went. We write it down."
- **Line (Mia):** "And then?"
- **Line (boss):** "Then — the next call."
- **References:** `mia-sheet.png`, `boss-sheet.png`, `operator-1-sheet.png`, `operator-2-sheet.png`, `operator-3-sheet.png`, `office-top-down.png`
- **Prompt:** `A dim grey-green paper call center lit by cold teal fluorescent light. A paper young woman in a yellow blazer and coral skirt with a brown briefcase, the only colored figure in a monochrome paper world, walks past the cubicles beside a heavy bald paper boss in a grey suit, who gestures lazily at the desks as he talks. The camera tracks behind them. The operators they pass are each doing something different: one ends a call and crosses a line off a paper list, one rubs his eyes, one drinks coffee, one nods off over his keyboard and jolts awake. Nobody looks at her.`

### 8. The CALL key (6 s)

- **What happens:** Mia at her own desk. She drops her mobile into the briefcase, puts on the headset, takes a breath, and presses the big CALL key on the desk phone. It lights up.
- **Camera:** medium close-up from the side of the desk, ending on her finger on the key.
- **Sound:** a dial tone in the headset.
- **References:** `mia-sheet.png`, `office-top-down.png`
- **Prompt:** `The paper young woman in the yellow blazer sits at a grey paper cubicle with a monitor and a paper desk phone that has one large key labeled "CALL". She drops her mobile phone into the brown briefcase standing on the desk, puts on a black paper headset, and presses the large key with one finger; the key lights up. Medium close-up from the side of the desk, the camera moves in toward her hand. In the background other operators keep working, one stretching, one typing.`

### 9. Unknown (5 s)

- **What happens:** The music is gone. The briefcase on her desk starts to tremble. She frowns, reaches in and takes out her phone. The screen says "Unknown".
- **Camera:** close-up on the briefcase, then tilting up to the phone in her hand.
- **Sound:** only the vibration.
- **References:** `mia-sheet.png`
- **Prompt:** `Close-up of a brown paper briefcase on a grey paper desk. It starts vibrating and slides slightly across the desk. A paper hand in a yellow sleeve reaches in and takes out a mobile phone; the glowing screen shows an incoming call from "Unknown". The camera tilts up from the briefcase to the phone. Cold teal office light, dark background out of focus.`

### 10. Her own voice (6 s)

- **What happens:** Still wearing the headset, she slowly raises the mobile to her ear. Silence. She says hello — and hears her own voice answer in the headset. Her eyes widen. The yellow of her blazer drains to grey. Cut to black.
- **Camera:** close-up on her face, very slow push in.
- **Line (Mia, into the mobile):** "Hello?.."
- **Sound:** total silence; then, a beat later, her own voice in the headset: "Hello?.."
- **References:** `mia-sheet.png`
- **Prompt:** `Close-up of the paper young woman wearing a black paper headset. She slowly raises a mobile phone to her ear and says one quiet word. A moment later her big paper eyes widen in realization and she freezes. The yellow of her blazer slowly fades to grey. Very slow push in on her face, the dark office behind her out of focus, cold teal light.`

### Title card (4 s)

- Hard cut to black on her inhale.
- The title in white paper letters on black, a single hit in the music.
- Below it, the tagline: "Your feedback is very important to us."

## Open questions

- Title: "Exit Interview" is a working option.
- Heroine's name: "Mia" is a working option.
- Higgsfield model: defines the maximum clip length and how dialogue and lip-sync are produced.

## Results

None yet.
