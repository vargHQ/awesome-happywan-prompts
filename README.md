# Awesome HappyWan prompts

> HappyWan prompts from X, re-run and measured: 45-second AI video, references, edits, prices.

![Awesome HappyWan prompts: 45-second AI video from one prompt, references and edits, every prompt re-run and measured](https://varghq.github.io/awesome-happywan-prompts/og.jpg)

**Awesome HappyWan prompts** is a curated list of the prompts people shared in the first days of Alibaba's HappyWan (released 2026-12-07), each credited and linked, and re-run by us on HappyWan with its price and time. The short version: HappyWan makes up to 45 seconds with sound in one generation, from $0.05 a second, with one cast from up to 50 reference images; Prime is the tier to use for 45-second clips and for iterating.

Updated 2026-12-08 from 142 launch-week posts on X (about 8.3M views). Website: [https://varghq.github.io/awesome-happywan-prompts/](https://varghq.github.io/awesome-happywan-prompts/). Guides: [varg how to](https://varg.ai/how-to/use-happywan).

## HappyWan in numbers

| | |
|---|---|
| Model | HappyWan by Alibaba, released 2026-12-07 (tested before launch as "Black Falcon"), in two tiers: HappyWan and HappyWan Prime |
| Length | 2 to 45 seconds in one generation, with dialogue, music and sound effects made in the same pass |
| Price on varg (480p / 720p / 1080p) | HappyWan $0.05 / $0.10 / $0.20 a second, Prime $0.068 / $0.14 / $0.28; a 45-second clip at 720p is $4.50 or $6.30 |
| Speed on varg, request to file | 10 s at 720p: 119 s on Prime, 390 s on standard; 45 s on Prime: 10-12 min (launch week) |
| What you attach picks the mode | text; one or two images (first and last frame); 3+ images or audio = up to 50 reference images and 10 audio clips; a video = an edit |
| Prompt length | up to 25,000 characters on varg, enough for a second-by-second beat sheet |
| Known issues | two of our three reference-image clips repeated about 25% of their frames; violence is softened; extend and reference videos are not on varg yet |

Measured on varg's production API on 2026-12-07/08, except where a source is named.

## Contents

- [A 45-second action set piece from one sentence](#one-sentence-action)
- [One uncut 45-second take, eight references](#one-take-with-references)
- [A dialogue scene where the model writes the lines](#model-writes-dialogue)
- [A tsunami in fourteen hard cuts, ending on a whisper](#disaster-fourteen-cuts)
- [Directing actors: tag every reference, give goals not emotions](#direct-actors)
- [One character for 45 seconds from one image](#one-reference-45s)
- [Same prompt, six video models](#same-prompt-six-models)
- [Three references and one spoken line](#three-references-one-line)
- [Edit a video: turn it into claymation](#edit-a-video)
- [A 30-second comedy as a timecoded beat sheet](#timecoded-beat-sheet)
- [Run these prompts](#run-these-prompts)
- [Questions](#questions)
- [Sources](#sources)

<a id="one-sentence-action"></a>

## A 45-second action set piece from one sentence

**Can HappyWan make a 45-second action scene from one sentence?** The most-saved HappyWan post of launch week (1,281 bookmarks, 388k views). A camera persona ("witnessed footage") and a rule for it replace a shot list.

![A battered red mech with a round shield and a horn-plated kaiju squaring off between San Francisco towers, made with HappyWan Prime on varg](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_85196ef5e006.jpg)

```text
Real-time, nine-shot 2.39:1 sequence in overcast downtown San Francisco: a battered red mech with a round shield and a gray horn-plated quadruped kaiju, both 180 metres tall and level with fifty-story rooftops, smash through the towers and square off at an intersection. Shoot it as witnessed footage, alternating shaky handheld telephoto from afar with street-level and helicopter views, where every camera jolt has a physical cause and falling slabs, hanging dust and pressure waves sell the scale across cuts
```

**Settings:** `happy_wan_prime, 45 s, 720p, 21:9`

**Our run:** $6.30, 12 min on varg. About nine cuts between helicopter, street and rooftop views; no repeated frames. [Watch it](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_712b6f143818.mp4).

**Seen on X:** [@adilinthewild](https://x.com/adilinthewild/status/2129363479937405438) (388k views, 1,281 bookmarks)

**Tips:**

- Give the camera a persona and a rule instead of shots.
- Name the format (2.39:1) and the shot count.
- Sell scale with debris, dust and pressure waves.

Full guide: https://varg.ai/how-to/make-a-45-second-ai-video

<a id="one-take-with-references"></a>

## One uncut 45-second take, eight references

**How do I make one continuous 45-second take with HappyWan?** "One continuous take with no cuts" plus a camera path. Eight reference images, each bound by number where it enters the story (437 bookmarks).

![A boy hugging a giant trout as he falls out of an upright wall of lake water while his grandfather hauls the rod, made with HappyWan Prime on varg](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_394323277d2d.jpg)

```text
45-second photorealistic live-action adventure comedy, one continuous take with no cuts and no dialogue, on a high mountain pasture at dawn where a whole lake stands upright on the meadow as a sixty-metre wall of clear water full of trout (@Image 1, @Image 2, @Image 3).

A cow (@Image 4) drinks straight from the wall's face while the heavy cinema camera rises up the water, flies over its top and dives back down to a grandfather (@Image 5) casting his old cane rod (@Image 6) sideways into it. He hooks the giant trout (@Image 7) he has been losing for years and cannot land it, so his bored, skinny grandson (@Image 8) kicks off his boots, dives into the wall, swims to the fish and bear-hugs it.

Grandpa hauls with his whole body and yanks boy and fish out onto the grass in one wet thud, laughs until he cries, drops the trout in his basket and walks off toward the hut, leaving the soaked, barefoot kid laughing at the sky. Only cowbells, wind, effort and laughter; no music.
```

**Inputs:** 8 reference images: three of the water wall, the cow, the grandfather, the cane rod, the giant trout, the grandson.

**Settings:** `happy_wan_prime, 45 s, 720p, 16:9`

**Our run:** $6.30, 11 min on varg, with references made on FLUX 3.1. Every beat landed in order. 24.6% of frames repeat the one before: check long reference clips. [Watch it](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_5a00e99c5db4.mp4).

**Seen on X:** [@axultan](https://x.com/axultan/status/2129703982604185998) (91k views, 437 bookmarks)

**Tips:**

- Bind each reference where it enters: (@Image 4).
- Describe where the camera goes, not the cuts.
- Make the references look the way the scene should: the wall took their shape.

Full guide: https://varg.ai/how-to/make-a-45-second-ai-video

<a id="model-writes-dialogue"></a>

## A dialogue scene where the model writes the lines

**Can HappyWan write and speak the dialogue itself?** 37 words gave a 45-second dinner comedy with cuts and spoken lines (230 bookmarks). On our run the model wrote its own punchline.

![Two men at a restaurant table, one in a suit refusing to pay the bill, made with HappyWan Prime on varg](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_48599c4ac9e9.jpg)

```text
45-second fast-cut, luxury-ad-style comedy where a smug gentleman in a suit lectures his friend over dinner on the art, until the friend asks about the bill and he refuses to pay.
```

**Settings:** `happy_wan_prime, 45 s, 720p, 16:9`

**Our run:** $6.30, 10 min on varg. The model's lines: "So you're paying the bill?" / "Absolutely not. I provide the conversation." [Watch it](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_745f5a7c093e.mp4).

**Seen on X:** [@madmadhere](https://x.com/madmadhere/status/2129357492165693793) (65k views, 230 bookmarks)

**Tips:**

- Length, genre and the turn of the joke fit in one sentence.
- Quote the lines yourself when the words matter: model dialogue can sound stiff.

Full guide: https://varg.ai/how-to/make-a-45-second-ai-video

<a id="disaster-fourteen-cuts"></a>

## A tsunami in fourteen hard cuts, ending on a whisper

**How do I prompt HappyWan for a disaster sequence?** Scale, then silence: three set pieces and a hard drop to one quoted line (215 reposts).

```text
45-second disaster blockbuster: a wave three times taller than the skyline eats a coastal megacity in fourteen hard cuts, swatting a cargo ship into a tower, swallowing a news helicopter and blasting a whole office out of its own windows, then drops to dead silence on a woman at a high window whispering "I love you" as the water fills the glass.
```

**Settings:** `happy_wan_prime, 45 s, 720p, 21:9`

**Our run:** Not re-run: our 45-second run on the standard tier ran past 30 minutes on launch day. Use Prime for 45 s ($6.30 at 720p).

**Seen on X:** [@adilinthewild](https://x.com/adilinthewild/status/2129371182948569104) (45k views, 232 bookmarks)

**Tips:**

- Put the cut count in the prompt.
- End on one quoted line and say "dead silence" before it.

Full guide: https://varg.ai/how-to/make-a-45-second-ai-video

<a id="direct-actors"></a>

## Directing actors: tag every reference, give goals not emotions

**How do I direct AI actors with reference images in HappyWan?** PJ Ace's five-step thread, the most-saved how-to of launch week (608 bookmarks): character sheets, "what to take and what to ignore" per image, GOAL / OBSTACLE / TACTIC, a geography lock, a lens per shot.

![A laughing bride dancing with a hooded skeleton under string lights, made with HappyWan Prime on varg](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_364fb8f8f24f.jpg)

```text
[DEATH - SHOW ME - P2 SC4-C - EXT. GARDEN WEDDING DANCE FLOOR, NIGHT, STRING LIGHTS - LATE 20s WEDDING - 10s - 4 SHOTS, HANDHELD, ANAMORPHIC, 180 RULE, NEW ANGLE EVERY SHOT - v2]
@Image1 - Death. Character appearance only. Ignore the grey background, split panels and the wooden staff; no staff or scythe in this scene.
@Image2 - Jessie, late 20s, the bride. Character appearance only: exact face, long light brown hair half up, simple white lace wedding dress, short veil. Ignore the white background and split panels.
@Image3 - Garden wedding venue at night. Environment and layout only, never copy framing: wooden dance floor under rows of warm string lights, trees and a white tent at the edges, deep night beyond.
@Image4 - Lighting, grade and mood reference only, never copy framing or the people in it.
LOOK: A frame from a large-budget live-action feature, photographed, never rendered, never CGI. Native 21:9, 2.39:1, vintage 2x anamorphic glass, wide open, shallow depth of field. Elongated VERTICAL oval bokeh on every string-light bulb behind them; edge falloff, gentle barrel curve, natural vignette, soft halation on the bulbs. Real 35mm film, tungsten-balanced 500-speed colour negative grain.
LIGHTING: Grade of @Image3 and @Image4. Night. The only light is the warm string lights overhead and around the floor, a soft warm top light on faces, a warm rim on Jessie's veil and on the edge of Death's hood and skull, deep dark beyond the lights. Faces readable with catchlights. Never flat, never daylight.
REALISM: Real skin, freckles, flushed happy cheeks, a few loose strands of hair. Real lace and tulle with weight. Guests are soft, dark, out of focus shapes dancing in the background, never sharp, never looking at camera. Death is real weathered bone and worn black velvet.
GEOGRAPHY AND 180 LOCK: Jessie is always frame LEFT of Death, Death always frame RIGHT. He starts at the dark edge of the dance floor; she comes to him and pulls him into the light. The camera stays on the dance-floor side and never crosses: screen direction holds across every cut.
CONTINUITY LOCK: Exactly ONE Jessie and ONE Death, never doubled. Background guests stay soft and anonymous; no one reacts to Death. Death's eye sockets stay dark; nothing glows. Death's skull is rigid bone: no jaw movement, no facial expression.
COSTUME LOCK: Jessie as @Image2. Death as @Image1, hood up.
CAMERA, HANDHELD THROUGHOUT: Photoreal live-action cinema, native 21:9, 2.39:1, vintage 2x anamorphic. Real operator-held camera moving among the dancers like a wedding shooter: constant organic shake and breathing, a slight bob with the operator's steps, quick imperfect reframes that land a beat late, focus that hunts and breathes. Never locked off, never gimbal-smooth, never violent. Lenses: 35mm (63 degree FOV) wide, 50mm (47 degree) medium, 85mm (29 degree) close. Every shot a NEW perspective. HARD CUTS. No zoom. No cloning.
BRIEF: Her wedding, late twenties. Death has been at every big moment of her life, always at the edge. Tonight she won't let him stay there. She drags him onto the dance floor, and he is terrible at it: he steps on her feet the whole song, and she doesn't care. Register: warm, romantic, gently comic, never horror.
WHO IS WHO: Jessie, the bride in white, frame LEFT. Death, the hooded skeleton in the black robe, frame RIGHT.
DIALOGUE: None. Nobody speaks.
VOICE: Jessie only, never words: a delighted laugh when he steps on her foot.
ACTING TASK:Jessie - GOAL: get him into her life, properly, tonight. TACTIC: take both his hands and walk backwards, pulling, smiling at him until he gives in.
Death - GOAL: stay out of the way. OBSTACLE: she won't let go. TACTIC: lean back and resist politely, then give up and dance stiffly, watching his own feet, getting it wrong with great concentration.
SHOT 1 (0-3s) - WIDE, 35mm, 63 degree, handheld at chest height from the edge of the crowd, only one soft out-of-focus shoulder at the very edge of frame, guests dancing with their backs mostly to camera. Everything visible in the first frame: the dance floor under the string lights, soft guests dancing, Death standing alone at the dark edge of the floor at frame RIGHT, half out of the light. Jessie, frame LEFT, in her dress, sees him and starts toward him.
SHOT 2 (3-5.5s) - MEDIUM, 50mm, 47 degree, handheld at the edge of the floor, a new axis. Focus on their hands. Jessie takes both of his bony hands in hers and leans back, pulling. Death leans back the other way, resisting, then lets himself be pulled one stiff step into the light.
SHOT 3 (5.5-7.5s) - CLOSE, 85mm, 29 degree, handheld at floor level among the feet, the wooden boards and string-light reflections in the soft foreground. Her white satin shoes and the hem of her dress; his heavy dark boot under the black robe lands squarely on top of her satin toes and presses down; her foot jerks and lifts.
SHOT 4 (7.5-10s) - TWO-SHOT, MEDIUM CLOSE, 50mm, 47 degree, handheld from one side only with small drifts, never circling, string-light bokeh behind. Jessie stays frame LEFT and Death frame RIGHT for the whole shot. She winces, then bursts out laughing and keeps dancing with him, her hand on his shoulder. Death looks down at his feet, then at her, and keeps going stiffly. Hold.
SOUND: <the murmur of a party>, <glasses clinking somewhere>, <shoes shuffling on wooden boards>, <a soft thud of his boot>, <her surprised laugh>, <velvet and tulle brushing>. No music, no score, no subtitles, no on-screen text.
STRICTLY EXCLUDE: no guest looking at Death or at camera; no sharp background faces; no words; no kiss; no scythe or staff; no readable signs; no repeated camera angle; no crossing the axis; no duplicated characters; no frozen opening frame.
```

**Inputs:** 4 reference images: a character sheet of Death, a sheet of the bride, the night garden venue, a lighting reference.

**Settings:** `happy_wan_prime, 10 s, 720p, 21:9`

**Our run:** $1.40, 264 s on varg. All four shots as written; she stays frame left and he frame right. 24.9% repeated frames. [Watch it](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_cd13dbada4cb.mp4).

**Seen on X:** [@PJaccetturo](https://x.com/PJaccetturo/status/2129977577762894143) (44k views, 608 bookmarks)

**Tips:**

- "Character appearance only. Ignore the grey background."
- GOAL / OBSTACLE / TACTIC for each actor.
- Lock who is frame left and right; one lens per shot.
- Run 2-4 takes and keep the best.

Full guide: https://varg.ai/how-to/direct-ai-actors-with-reference-images

<a id="one-reference-45s"></a>

## One character for 45 seconds from one image

**Can one reference image hold a character for 45 seconds?** Plain story beats in order, no shot numbers, and one image of the girl (113 bookmarks). Its author puts the price at a third of Seedance's.

```text
a lost girl runs through the forest. she hears wolves in the distance. she takes out a glowing jewel and says she will make sure she gets it back. extreme close up of jewel. then focus back to the girl's face as she notices the wolves. she puts the jewel back and runs. shots of her jumping over fallen tree. she arrives at a large castle. It looks empty. As she approaches the door, it opens by itself. The girl is frightened, but she tells herself, it's ok.

action sequence. fantasy. night time.

animation. extreme close ups. alternative camera angles. Wide angle shots.
```

**Inputs:** 1 reference image of the girl.

**Settings:** `happy_wan, 45 s (on varg, one image is the first frame; pin the reference-to-video route to use it as a reference)`

**Our run:** Not re-run by us.

**Seen on X:** [@martinleblanc](https://x.com/martinleblanc/status/2129923000984015019) (12k views, 113 bookmarks)

**Tips:**

- Write the beats in order; let the model pick shots.
- Put the style words last.

Full guide: https://varg.ai/how-to/use-happywan

<a id="same-prompt-six-models"></a>

## Same prompt, six video models

**Is HappyWan better than Seedance 2.5, Kling 4, Wan 3 or Veo 3.1?** Side-by-side tests were what testers argued about most. We ran one fight prompt on six models on varg.

![The same alley fight from HappyWan, HappyWan Prime, Wan 3, Seedance 2.5, Kling 4 and Veo 3.1, with price and seconds](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_fe5e9bd3a44c.jpg)

```text
Night, a narrow rain-soaked alley lit by pink and teal neon. A woman in a black leather jacket and a man in a grey hoodie fight hand to hand. He throws a spinning kick; she ducks under it, drives an elbow into his ribs and a palm strike to his chest. He flies back into a stack of wooden crates that burst apart, splinters and rain spraying through the light. She resets her stance, breathing hard. Handheld camera circles tight around them, one brief slow-motion beat on the crate impact, then full speed. Cinematic, gritty, wet reflections on the pavement. Sound: heavy rain, sharp hits, grunts, wood cracking, a distant siren.
```

**Settings:** `10 s (Veo 3.1: 8 s), 720p, 16:9`

**Our run:** HappyWan $1.00 / 390 s · Prime $1.40 / 119 s · Wan 3 $1.00 / 182 s · Seedance 2.5 $2.33 / 408 s · Kling 4 $1.57 / 990 s · Veo 3.1 (8 s) $3.20 / 81 s. [Watch it](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_bb9039fc3f64.mp4).

**Seen on X:** [@alien_insurance](https://x.com/alien_insurance/status/2130029424154116363) (the prompt); [@omidaziz](https://x.com/omidaziz/status/2130013025180733886) (HappyWan vs Seedance 2.5)

**Tips:**

- Keep a comparison prompt under 4,000 characters so every model takes it.
- One prompt is one sample: run yours before a batch.

Full guide: https://varg.ai/how-to/best-ai-video-generators

<a id="three-references-one-line"></a>

## Three references and one spoken line

**How do I put a person, a product and a place into one HappyWan scene?** Our own test: a person, a product with a printed name and a location, and one quoted line.

![A woman in a yellow raincoat pouring tea from a black EMBER thermos at a ramen stall at night, made with HappyWan Prime on varg](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_b02f0a89896c.jpg)

```text
The woman in Image 1 stands under the red paper lantern of the ramen stall in Image 3 on a rainy night. She unscrews the orange cap of the thermos in Image 2, pours steaming tea into the cap and says with a grin: "Warm enough?" Rain patters on the awning, distant traffic. Slow push-in, 35mm, cinematic.
```

**Inputs:** 3 reference images: the woman, the thermos printed EMBER, the ramen stall.

**Settings:** `happy_wan_prime, 8 s, 720p, 16:9`

**Our run:** $1.12, 143 s on varg. Face, label and stall kept for all 8 seconds; she says the line. No repeated frames. [Watch it](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_b596899cd738.mp4).

**Tips:**

- Call references Image 1, Image 2 in the order you attach them.
- Quote the line and say who says it.

Full guide: https://varg.ai/how-to/direct-ai-actors-with-reference-images

<a id="edit-a-video"></a>

## Edit a video: turn it into claymation

**Can HappyWan edit a video I already have?** Attach a clip, say what changes and what stays. Billed for the source seconds too.

![A woman turned into a plasticine claymation figure by a HappyWan edit on varg](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_c7a0137fb060.jpg)

```text
Turn Video 1 into stop-motion claymation: plasticine skin and hair with visible fingerprints, a felt yellow raincoat, a painted cardboard backdrop, slightly choppy 12 fps motion. Keep her pose, her words and the timing.
```

**Inputs:** one 5-second video.

**Settings:** `happy_wan, edit, 720p`

**Our run:** $1.02 (5 s of output plus 5 s of source), 363 s on varg. Pose, timing and speech kept. [Watch it](https://s3.varg.ai/files/194b94d0-58ff-4e8b-91de-4f1959d04013/file_cf7135556a42.mp4).

**Seen on X:** [@alibaba_cloud](https://x.com/alibaba_cloud/status/2129975796445970693) ("precision editing" in the launch post)

**Tips:**

- Say what must stay: pose, words, timing.
- An edit costs output plus source seconds.

Full guide: https://varg.ai/how-to/use-happywan

<a id="timecoded-beat-sheet"></a>

## A 30-second comedy as a timecoded beat sheet

**How do I write a timecoded HappyWan prompt?** One line per beat with camera, action and sound, one lip-synced line, an exclusion list: the shape the most controlled long takes use.

```text
A 30-second photoreal comedy short told in one continuous story, shot like a premium feature film: natural, neutral cool fluorescent color (no yellow, orange or sodium cast), heavy rain at 3 a.m. Location: the 24-hour laundromat from Image 11 and its glass entrance door with the small brass bell from Image 12. Every character must match its reference exactly: the astronaut in the white EVA suit with the gold mirrored visor (Images 1-2), the white yeti (Image 3), the mummy (Image 4), the vampire count with the red-lined black cape (Images 5-6), the bedsheet ghost (Image 7), the swamp creature (Image 8), the werewolf in the red flannel shirt (Image 9), the purple octopus in the yellow raincoat (Image 10).
0-4 s: Static wide. The astronaut sits alone on a plastic chair watching one dryer spin. Rain streams down the big window. A fluorescent tube flickers once.
4-8 s: Reverse angle on the door: the bell jingles, the yeti ducks in carrying an overflowing laundry basket and shakes the rain off his fur; drops spray across the astronaut's visor. Behind him the mummy and the vampire come in under black umbrellas.
8-14 s: Four quick shots: the mummy unwinds a long strip of his own bandage straight into a washer; the octopus loads three machines at once, one tentacle per door; the ghost climbs into a dryer and tumbles peacefully; the werewolf carefully folds tiny socks.
14-19 s: Slow dolly through the busy room, everyone doing laundry side by side; the swamp creature drips on the bench next to the astronaut. In the background the vampire drops his red cape into the astronaut's open washer without noticing.
19-25 s: Close: the astronaut's washer beeps. He opens the door and pulls out his spare spacesuit: it is completely bright pink. He holds it up. One by one every creature turns to look.
25-30 s: The vampire beside him looks at the pink suit, then at his own empty hanger, and says deadpan in a deep Transylvanian accent: "Separate your colors." The astronaut slowly turns his gold visor toward the camera; the whole room is reflected in it.
Real fur, wet cloth, believable physics, handheld in close shots, locked-off in wides. Native sound: rain, washer rumble, dryer hum, door bell jingle, fur shake, the washer beep, the one line of dialogue with exact lip-sync, a beat of silence. No music, no subtitles, no text.
```

**Inputs:** 12 reference images (the characters, the laundromat, the door).

**Settings:** `happy_wan_prime, 30 s, 1080p`

**Our run:** Not re-run by us. varg takes prompts up to 25,000 characters on HappyWan.

**Seen on X:** [@blyth_ai](https://x.com/blyth_ai/status/2130077529754960125) (demo prompt); [@sarpstar](https://x.com/sarpstar/status/2130039577456857355) ("scenes, actions and dialogue to the second")

**Tips:**

- 0-4 s, 4-8 s…: camera, action, sound per beat.
- One quoted line with the beat it is spoken in.
- End with what must not appear.

Full guide: https://varg.ai/how-to/make-a-45-second-ai-video

## Run these prompts

Every prompt here runs on [varg](https://varg.ai): one key for HappyWan and every other video, image, voice and music model, at the provider's price.

**In Claude, ChatGPT, Cursor or any MCP client:** add the varg MCP server `https://mcp.varg.ai/mcp` (sign in, no key) and paste a prompt with "on HappyWan Prime, 45 seconds". It shows the price before each clip.

**In Claude Code, Codex or Grok:** install the HappyWan skill, then ask in plain words.

```bash
npx skills add vargHQ/skills --skill happy-wan --skill varg-ai
```

**From the API:**

```bash
curl -s -X POST https://api.varg.ai/v2/video \
  -H "Authorization: Bearer $VARG_API_KEY" -H "Content-Type: application/json" \
  -d '{"model":"happy_wan_prime","prompt":"…","duration":45,"resolution":"720p","aspect_ratio":"16:9"}'
```

The call returns a job id; poll `GET https://api.varg.ai/v2/jobs/<job_id>`. Attach `files` for image-to-video, references or an edit. A new varg account gets $2.00 free: two 10-second clips on HappyWan.

Guides with every step:

- [How to use HappyWan: 45-second AI video and prompts](https://varg.ai/how-to/use-happywan)
- [How to make a 45-second AI video in one take](https://varg.ai/how-to/make-a-45-second-ai-video)
- [How to direct AI video actors with reference images](https://varg.ai/how-to/direct-ai-actors-with-reference-images)
- [Best AI video generators in 2026: 6 compared](https://varg.ai/how-to/best-ai-video-generators)
- [HappyWan API on varg (price, call, FAQ)](https://varg.ai/happywan-api)
- [HappyWan vs Seedance 2.5](https://varg.ai/compare/happy-wan-vs-seedance-2-5)
- [The happy-wan agent skill (routes, prompts, recipes)](https://github.com/vargHQ/skills/blob/main/happy-wan/SKILL.md)
- [HappyWan on varg: model spec](https://varg.ai/models/happy_wan.md)

## Questions

### What is HappyWan?

Alibaba's video model, released on 2026-12-07. It makes up to 45 seconds of video with sound in one generation, from text, one or two frames, up to 50 reference images and 10 audio clips, or a video to edit. It ran on Higgsfield's arena as "Black Falcon" before launch and was #1 there.

### How much does HappyWan cost?

On varg $0.05, $0.10 or $0.20 a second at 480p, 720p or 1080p; HappyWan Prime $0.068, $0.14 or $0.28. A 10-second clip at 720p is $1.00 or $1.40. That is fal's list price, with no markup. An edit is billed for the source seconds too.

### Is HappyWan better than Seedance 2.5?

Cheaper ($1.00-1.40 against $2.33 for the same 10 seconds on varg) and it makes 45 seconds at once. Testers on X split on quality: better physics and motion in some tests, weaker character consistency in others.

### HappyWan or HappyWan Prime?

Prime costs 1.4 times as much and came back about three times faster on varg (119 s against 390 s for 10 seconds at 720p). Use Prime for 45-second clips and while you iterate.

### Why does my HappyWan clip look choppy?

Some clips repeat frames, the most repeated complaint on X. Our text-to-video clips had none; two of three reference-image clips repeated about a quarter of their frames. Re-run or interpolate.

### Can I use these prompts?

Yes. Each prompt is credited to the person who posted it, with a link to the post. The images and clips here were made by varg with HappyWan and show made-up people and brands.

## Sources

- [HappyWan launch post, 2026-12-07](https://x.com/HappyWanAI/status/2129968179116113926)
- [Alibaba Cloud launch post](https://x.com/alibaba_cloud/status/2129975796445970693)
- [Higgsfield: #1 on its arena as Black Falcon](https://x.com/higgsfield/status/2129964158141775933)
- [fal endpoints](https://x.com/fal/status/2129968026179019229)
- [fal model page and prices](https://fal.ai/models/alibaba/happy-wan/text-to-video)

## Add a prompt

Open a pull request that adds an entry to `items.json`: a HappyWan prompt you or someone else posted, the link to the post, and what it made. Then run `python3 build.py`. Prompts made on HappyWan only, no real people's faces without their consent, no other brands' logos.

## Credits and license

Prompts are quoted word for word and belong to their authors, linked next to each one. Every image and clip linked here was made by varg with HappyWan (references with FLUX 3.1) and shows made-up people and brands. Text and code: MIT.

Made by [varg](https://varg.ai): one API, MCP and CLI for AI video, image, voice and music models. Browse more at [varg how to](https://varg.ai/how-to/).
