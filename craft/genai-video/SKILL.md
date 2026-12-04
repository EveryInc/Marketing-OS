# GenAI Video

*A MarketingOS workflow loads this file; it is not called on its own. Make an ad or short film from generated footage, from brief to posted cut, covering plates, takes, voice, lip sync, a code edit, measured checks, notes rounds and cost. Use for any video whose pictures come from an image or video model.*

How to make a video ad or short film whose footage is generated, and carry it through
rounds of notes to a cut that posts. It covers what to settle before any model runs, how
to shoot, how to make a generated person talk without looking generated, how to edit in
code, how to check a file the agent cannot watch or hear, what it costs, and what to
write down so another agent can pick the work up.

**Evidence and limits.** Two finished spots, each one invented host talking to camera in
a period television look: a 39-second pitchman ad (4 cuts in about a day) and a
71-second spoof of a television cooking show (14 cuts over 4 days). Unmarked rules held
on both. **[1]** marks a rule from one spot; **[test]** a single comparison. Numbers are
what was measured on those spots: use them as starting bars and re-measure. Not tried:
two people in one shot, dialogue, fast action, takes longer than 12 seconds, vertical
video. Models change quickly, so re-test model behaviour on each new video, and update
this file when a production teaches something different.

## When to invoke

- A video ad, spot, infomercial, character film or social video made from generated
  stills and generated footage
- Revising a generated-footage cut after notes, including "her mouth looks wrong",
  "sounds AI", "feels shaky"
- Adding a generated character, voice or scene to an otherwise designed video
- A whole-film review before calling a cut final

Not for videos drawn entirely in code, and not for editing a video file someone
supplied.

## Eight rules that explain the rest

1. **Fix it at the cheapest stage.** A talking take cost twenty to fifty times what a
   still cost, and took minutes where a still took seconds. A note after the edit costs
   a round. Nothing goes to a video model until the script, shot list, character and
   stills are approved.
2. **Models never draw anything that must be exact.** Logos, prices, type, phone numbers
   and screens are made in code and laid on in the edit.
3. **The take's own sound is the voice, and lips match best on the take the voice was
   recorded on.** Do not dub. If the sound must change, change its own picture the same
   way.
4. **Measure the finished file.** The agent cannot watch or hear playback. Every
   statement about a cut is a measurement, a count of frames looked at, or marked "not
   checked". Never claim a fix from how it was built.
5. **Review models give leads.** A watching or listening model's remark is something to
   measure, never something to report.
6. **Write the bar before looking, with the clock time, and do not move it.** A miss is
   reported as a miss. If part of the bar was written after seeing results, say which
   part.
7. **A note is about one layer. Change that layer and say what else moved.** Before
   replacing anything the human approved, list everything it does besides the obvious.
8. **Every delivered cut stays alive.** A change is a new version with its own link. The
   last approved cut is the fallback and is never touched.

## Order of work

| # | Stage | What the human approves | A mistake here costs |
| --- | --- | --- | --- |
| 1 | Research | The one idea in a sentence; reference ads and why they worked; the audience | nothing |
| 2 | Script | Timed lines, one spoken line per shot, read aloud. Write the treatment with `craft/compound-copywriting/references/video-treatments.md` | nothing |
| 3 | Shot list | One row per shot: line, seconds, framing, one action, what the edit adds, sound | nothing |
| 4 | Cast and look | One character from a few options; one character sheet; reference images for the look | a still |
| 5 | Plates | One still per shot, made from the character sheet, laid out in order | a still |
| 6 | Route test | One line through each candidate route (see "Pick a route"); which layer they like: picture, voice or movement | two or three takes |
| 7 | Takes | Nothing yet: each take is checked by machine before it enters the cut | a take: 20 to 50 stills |
| 8 | Graphics | Titles, cards, prices, end card, drawn in code | nothing |
| 9 | Edit | The cut. A re-render takes 1 to 2 minutes and costs nothing | a notes round |
| 10 | Checks | The delivery note: measured, not confirmed, not checked | |
| 11 | Notes rounds | Each new version | see "Money" |
| 12 | Final pass and post | The posted file | |

A film that fails as stills is not rescued by motion. Update the production log at every
stage, before replying. Untried and worth testing: an animatic (plates cut to a voice
track) before paying for takes.

## Before any model runs

- **Fixed and open.** Write down what the human has fixed (offer, words they want, words
  they ban, look, character) and what is open. Ask about open items. Do not invent them.
- **Inventory every exact value.** List each place a price, date, name or claim will
  appear: spoken lines, pop-ups, lettering on props, cards, the end card. One price
  lived in five places. When a note changes it in one, list all the places before
  starting and say in the same reply what the others still say. [1]
- **Ask whether a number is locked before shooting a line that says it.** A price change
  in mid-production cost a tenth of the budget, including a 12-second take that was one
  minute old. [1]
- **Check the offer against the live page.** Keep a list of anything that will be on
  screen on the human's word only.
- **Ask which props are jokes before making the plate.** A joke prop set among offer
  props has to look like a different kind of thing and sit apart from its twin, and no
  caption over the group may claim it: under a sticker saying everything shown was
  included, 3 of 3 viewers watching with no sound still listed the two joke titles as
  part of the offer. [1]
- **Start clearance now** (see "Clearance"), not at the final cut.
- **Re-read the shared notes** for requests that arrived somewhere else, now and before
  every round. A logo request once waited seven hours.

## Pick a route for each shot

| The shot | Picture | Sound | Watch for |
| --- | --- | --- | --- |
| Host talks while doing something (pours, whisks, holds a prop) | Talking take: plate plus reference voice into a video model that speaks the line | The take's own | A wide, busy mouth; one action only |
| Host only talks to camera | The same talking take. Lips match because picture and voice were made together | The take's own | If the human finds the mouth too big, see "Mouth and lip sync" and show them both routes on one line before choosing |
| Silent insert, prop or exterior | Silent image-to-video take | Effects and music from the edit | The first second: a prop can start out of frame |
| Something exact on a prop (an app icon on a screen) | Flat green in the plate, a silent take, then the official file laid on the green frame by frame in code: find the green, warp the file to its corners, keep it square, animate it there (dim, then lit) | A beep or tone from the edit | Shoot close enough for it to read; the prop stays an invented, unbranded design |
| Words that must move with a prop (a price tag in the hand) | Printed into the plate; the take prompt says the lettering never changes | The take's own | Read the lettering in frames across the whole take |
| A list, an offer, a card, the end card | Graphics in code over a still with a slow push-in, or over a quiet take | A voice-only take underneath | Graphics leave before the next transition |
| A line with no face on screen | A voice-only take shot on any tight plate; only its sound is used | That take's sound | Tell listening models the line is an aside |

**Run the route test on the hardest line, with the bar written first, and report it take
by take.** A mouth bar failed on the test line because that take was already the calmest
of the three, then passed on the two worst. [1]

## Plates

- Every plate comes from the one character sheet, so the person stays the same. Invented
  people only, or a person who has agreed to be filmed. Never another living person's
  face or name.
- Anything replaced later is flat green in the plate. Lettering that must hold is named
  word for word in the prompt.
- A period television look came from "freeze-frame from a VHS recording of a 1994 ...
  show", everything in focus, flat front light. The still model added thin black side
  bars at 4:3; plan a 5% enlarge. [1]
- To change some props and keep the rest, edit the old plate with an image model: name
  what stays "exactly as it is", describe the new things by what they are not ("not
  leather, no gold"), and list the full order. Two tries, both right. [1]
- When a plate changes, look again at every graphic placed for the old one. A sticker
  met a taller stack of books. [1]

## Takes

- **One shot, one action.** Lock the camera off. Pushes, zooms and pans are steadier and
  free in the edit.
- **Draft resolution first.** Draft footage warps hands, teeth and faces in places and
  no edit fixes that. Find out early whether the tool can finalize the same clip at full
  resolution, by when, and at what price. A re-shoot at full resolution is a new clip,
  voiced fresh; finalizing keeps the clip.
- **Expect several tries and quote them.** One line took five takes to hold an accent;
  one took three to say one word. Before a round, say how many takes and what they cost.
- **Two takes on the same plate, cut together, are a jump cut.** Plan a second angle, or
  punch one in 10 to 15% in the edit with a static crop. [1]
- **Check every take before it enters the cut:** two transcripts from different models
  (the words, nothing added); when speech starts and ends; the longest pause; median
  pitch within 10% of the character's; frames across the whole clip for hands, props and
  stray text.

### Take prompt, calm host

```
The woman in the image is [who she is]. She speaks straight into the camera,
word for word: "[LINE]" She says the line once only and adds no other words.
[Pronunciation of any hard word.] [The number, named twice.]
Her delivery is even and relaxed: no word is punched, stretched or stressed hard.
She begins speaking within the first half second of the clip.
The reference audio is only for the sound of her voice; she does not say its words.
Her voice is exactly the voice in the reference audio: [voice: age, texture, accent].
She talks the way a friend talks across a table, never like an announcer or a
commercial. Her lips part only a little and she never opens her mouth wide.
[One action, tied to a word in the line.]
After the last word she stops talking and holds a small closed-lip smile at the
camera, silent and still, until the end of the clip.
[What stays put. Any lettering that must not change. Anything that stays green.]
There is no studio audience: no applause, no cheering, no laughter.
The camera is fixed on a tripod: no zoom, no push-in, no cut.
Keep the same face, clothes and set as the image. [The look.] No music.
No captions, subtitles, logos or new text appear anywhere.
```

For a loud character, swap the delivery lines for the character's ("shouting fast like a
1980s late-night TV salesman, recorded live in the studio; big, clearly articulated
mouth movements"). Inputs: the plate, a reference voice clip, 4 to 12 seconds, the
aspect ratio of the final cut.

### Phrases that changed the take

| Phrase | What it fixed |
| --- | --- |
| "never like an announcer or a commercial" | The largest single improvement to the voice |
| "says the line once only and adds no other words" | The model repeating the end of a line |
| "There is no studio audience: no applause, no cheering, no laughter." | Crowd sound the model adds unasked |
| "Slack" is "slak", rhyming with "black" / "KOH-wur-ker", first syllable rhymes with "go", never "cow" | A mispronounced word; held on every re-shoot |
| "the number 18, never eighty" / "sixteen", never "sixty" | Number twins; right first time |
| The action is under way on the first frame; "begins speaking in that same moment, with no pause"; "her first word is heard within the first second" | A 2.7 s silent lead-in became 0.5 s |
| "holds a small closed-lip smile ... silent and still, until the end of the clip" | A 0.2 s tail became 1.3 s: room for a dissolve or a reaction |
| "stays a flat, solid green for the whole clip; nothing ever appears on it" | A green screen that stays green |
| "the lettering stays exactly as in the image and never changes or blurs" | Words on a prop |

### Asked for and not delivered

- "Natural mouth movements": no change. The small-mouth lines helped some takes and not
  others. A wide mouth is the video model's habit, not a prompt problem. [1]
- Pace and pauses come as a pair. "Briskly" gave no pause and a rushed read; "unhurried"
  gave the pause back; "run the two sentences together as one thought" made the pause
  longer (1.30 s against 1.15 s). [1]
- "Slower" came back at the same speed of speech with pauses added (5.1 syllables a
  second of talking in both takes). Stress on a named word failed in three takes. Fix
  both in the sound. [1]
- An avatar model asked twice for an open laugh kept the mouth small both times: it
  takes expression from the sound, not the prompt. Asked twice to keep the hands still
  and then rest one on a named prop at a named word, it failed two different ways (one
  take never touched the prop, one reached early). Look for a take that already does the
  action. [1]

## Voice and speech

- **Each take's own sound is the voice.** A recorded line, or the sound of an earlier
  good take, goes in only as the reference that steers the take. It is never in the cut.
  The cost: the voice is not identical from shot to shot. Say so at delivery.
- **Ask which layer the human liked before replacing anything.** The approved voice was
  once the video model's own, not the voice-model recording. Replacing it was the
  largest mistake of that production.
- **Do not dub and lip-sync footage that already talks.** A clean recorded voice synced
  onto every shot was rejected and made the picture feel shaky (the liked voice sat at
  291 to 320 Hz, the dub at 134 to 250 Hz). A lip-sync model over a talking take left
  the mouth the same in 8 of 10 matched frames.
- **Hold an accent with the prompt and the reference together**, and check every take
  with a listening model.
- **Pace: measure syllables a second for every line in the finished cut.** The bar that
  drew no complaint was 4.0 to 5.5 with pauses. The two lines called too fast measured
  6.4 and 6.5. A 1.25x speed-up of the whole cut was fine; 1.375x was called too fast
  and too much like AI. [1]
- **Pauses: print the gap at every join and the longest gap inside every line** in the
  render report. A transcript that fuses two lines into one sentence is a cheap sign the
  gap between them is too short.
- **A stock recorded voice is a different person.** Three stock voices read as late 20s
  to early 30s against a host in her late 50s (254 to 296 Hz against her 186 Hz).
  Measure pitch and ask a model how old the voice sounds before proposing one. [1]
- **Find out whether a model keeps a recorded voice or re-voices the line.** One model
  kept the recording only with a bare prompt and a sound file as long as the clip; with
  a long prompt it re-voiced the line, spoke parts of the prompt, and made up a word
  where the sound ended early. Prove which happened by lining the take's sound up
  against the file (0.97 when kept, 0.09 when not). [test]

### Edit the sound, then make the picture follow

A take's sound can be treated before the picture is settled:

- **Raise one word.** A word the model let fall low and quiet came level with the line's
  peak after a 5 dB lift with 40 ms ramps.
- **Cut a pause** in its quietest stretch with a 20 ms crossfade. Print the level every
  60 ms inside the pause first and cut around any breath.
- **Slow a line** by slowing its sound (0.9x, pitch kept).

Then the picture has to match the treated sound. Either re-time the take's own picture
the same way (best lips; see below) or make a new picture from the treated sound with an
avatar model (calmest mouth). Re-read every earlier note about a line before treating
it, and name the treated lines in the delivery note: no machine check says whether a
treated line sounds natural. [1]

### What a listening model can and cannot tell you

It is reliable for words, pauses, pace, stress and glitches. It cannot say how human a
voice sounds: two models gave 3 of 5 to the host's takes and to three stock recordings
alike, and one called a recording "real" and still gave it 3. A garbled take got 2. So
the score separates broken from fine and nothing finer; only the human's ears can settle
"natural", and the delivery note says so. Before changing the mix to fix "sounds AI",
run the same prompt on the takes as shot: they scored the same as the finished mix,
which showed in ten minutes that the mix was not the cause. Use one fixed, neutral
prompt and two model families. A prompt that says the voice is AI pulls every score
down, and a model's average moves 0.1 to 0.2 between passes on the same file. [1]

## Mouth and lip sync

**The trade, and it is the human's to make.** On a talk-only shot there are two pictures
for the same voice, and each fails a different way. [1]

| | The talking take's own picture | An avatar model's picture from the same sound |
| --- | --- | --- |
| Mouth | Wide and busy. Called out in three notes in one day, the first as an AI tell | Movement 40% lower; widest opening 19 to 38% lower |
| Lips against voice (fit 0 to 1, see "Measuring") | 0.33 to 0.56 on the untouched shots the measure can read, picture 35 to 80 ms ahead of the sound | 0.02, 0.15 and 0.34 on three shots. Approved for its calm, then called out two days after the cut was called final: the lips did not line up with the words |
| Hands and props | Do what the take prompt asked | Animates a still: loses the action, adds gestures of its own |

Show both on one line at the route test, with the trade said plainly, and let the human
choose. Do not let them find the second half of the trade in the final cut. The human
saw the difference at once; the measure only leans the same way (the three shots read
0.21 to 0.38 after the fix), so their eye decides and the number is the record.

**When the lips must match: put the take's own picture back under its sound.** If the
sound was treated after the take was shot, treat the picture the same way:

1. Match the two sounds one stretch of speech at a time (loudness curves, 5 ms steps).
   The differences in where each stretch lands give how much silence was cut and after
   which pause. Do not trust a note of what was done; one was off by 20 ms.
2. Take the same length out of the picture inside that pause, at the pair of frames that
   are most alike.
3. Make it a soft cut over 6 frames with shapes eased across (optical flow), and compare
   the largest frame-to-frame step at the cut with the take's own largest elsewhere.
   Over 6 frames it matched (2.12 against 2.11); over 4 it stood out (2.77).
4. If the sound was slowed, slow the picture by picking the nearest frame, and where a
   frame would repeat make one in-between frame instead (15 of 148 at 0.9x). Do not
   interpolate every frame.
5. Put the cut's sound under it, copied untouched. Bar: every stretch matches at 0.97 or
   better and lands within one frame.

A new take that ends sooner moves every later shot. Compare shot starts with the last
cut and say so.

**When the mouth must be calm: an avatar picture from the take's sound.** Keep the
talking take for its voice. Give an avatar model the plate and the sound, with a short
prompt: who she is, "talks calmly to the camera", "small, relaxed mouth movements; her
lips part only a little", how the shot ends, "fixed camera, no zoom, no cut". Shots
where she does something stay with the talking take; name them in the delivery note. Its
clip does not match the other takes out of the box (one model: 25 frames a second, 11:9,
softer, 5 to 10% darker, about 9% closer). Feed it the sound sped up by 25/24, relabel
its clip to 24 frames a second so each frame shows once, crop, sharpen and colour-match
against the take it replaces, and lay the voice back at its own speed. Measure sharpness
and average colour of both; thumbnails hide the difference. Raising the model's
audio-adherence setting from 1 to 2 moved the fit on one line from 0.39 to 0.46 (her own
take read 0.48) and left another line looking frame for frame the same. [test]

**Never blend two models' pictures of the same person inside one shot.** Her face
changes shape at the join. Cut, and change the shot size by a third or more so it reads
as a second camera; line the background up and match the colour by machine first. [1]

**Routes that did not calm the mouth.** A second avatar model and two lip-sync models,
each tried on one line, did not meet the bar, and a second video model driven by the
same sound moved the mouth as much and showed more teeth. [test]

**Measuring.** Find the face, track a box on the mouth, and take the share of dark
pixels in it as "opening" and its frame-to-frame change as "movement". Line opening up
against the loudness of the voice (250 to 3500 Hz) to get a shift and a fit from 0 to 1.
Report each changed shot beside the untouched shots in the same cut. Limits: validate
the measure on the untouched take first (it read one sentence of a take's own picture
and sound as 417 ms apart); it fails on side angles, on shots where she bends or turns,
and on the calmest takes; a watching model's lip-sync score is no substitute (11 passes
gave the same score to every take but one, her own and the avatar's alike). [1]

## Graphics and anything exact

- Get brand artwork from the human, not the live site. Give each logo its own input to
  the edit so it can be swapped alone. Never redraw a logo.
- The brand's colours, fonts and logo files apply by default. Set colours and fonts
  aside for a period look only when the human says so for that video. Logo files stay
  official either way.
- Draw titles and cards to match the human's reference images. Titles grow in and
  settle. Every graphic is gone before the next transition starts.
- Keep stand-in values plainly fake until the true value exists (for a US phone number,
  the 555-01xx range).
- When a value is baked into a graphics image, record its font, size, colour, position
  and shadow. To change words on a flat sheet later: load the true file (not a
  recompressed preview), re-draw the old words until they match the old pixels, then
  change only the text. The identity test says when the fit is right. [1]
- With no font to hand, words on a flat one-colour plate can be wiped with a clean row
  and moved as pixels. Check for a shadow and for stray pixels of the letter you cut.
  [1]

## Edit

Edit in code (Python with ffmpeg, Pillow, NumPy). Keep speed, levels, per-take in and
out points, joins and punch-ins in settings, so a note is a re-run and not a code
change.

- **Pick the output frame rate so each source frame shows once.** 24 frames a second
  sped up 1.25x is 30. A 1.12x speed-up at 24 dropped frames and read as shaky.
- **No freeze frames, no reversed footage.** Both were used to fill time and both read
  as generated.
- **A transition is a full dissolve or a clean cut.** A dissolve squeezed under 0.4 s
  reads as a stutter; turn it into a cut, and emit no fade at all for a cut (ffmpeg
  treated a zero-length fade as 25 frames). If the style has transitions, put a move at
  every scene change and leave no accidental hard cuts. [1]
- **Takes that talk to their last frame leave no room for a dissolve.** Ask for the
  silent hold, keep overlaps shorter than the silence at each end, and hold each clip's
  last frame briefly under the next so a short take cannot flash black.
- **A polish pass is mostly sound.** One steady room tone under everything at the level
  of the takes' own floor (about -52 dB), and a quiet music bed about 17 dB under the
  voice that dips about 10 dB more while she talks. Tape hiss at -68 dB hid nothing. [1]
- **At a straight cut, switch the sound with the picture** (20 to 30 ms fades). Keep
  long fades for dissolves. Keep each take's own sound from its first frame; a skipped
  second reads as a dropout. [1]
- **Set every effect's level by measuring it against the voice in the finished file.** A
  beep sat 8 dB over the line beside it through five approved cuts because the report
  gave the setting, not the level. Effects that worked sat about 12 dB under the voice
  and led the picture by a moment.
- **Do not end on silence.** Close on a short end card with the music up.
- **Check that a finishing effect survives the encoder.** Fine grain was gone after the
  encode. Texture must not look like text: a noise strip read as garbled type.
- **Draw stills and all graphics on one transparent layer** over the takes: one pass, no
  double encoding.
- **Master last:** one plain gain to the loudness target, no limiter if the peak allows,
  picture copied untouched. Check the channel count afterwards; one sound step wrote a
  single channel without saying so. [1]
- **After any change, compare shot starts with the previous cut.** Cutting one take's
  sound early moved the next shot by a frame.

## Checks: measure the finished file

Put these in the render's own report so they run every time.

| What | Bar used | How it can mislead |
| --- | --- | --- |
| Loudness | -14 to -16 LUFS where the platform publishes no number (one guide's range; the posted cut sat at -16.2); true peak at or under -1 dB [1] | |
| Level of each speaking shot | All within 3 dB | |
| Each effect against the line beside it | No effect louder than the voice | The edit's setting is not the level |
| Sound floor | No step over 6 dB between two quiet neighbouring 50 ms windows; nothing under -55 dB | A fix "by construction" still left -59 dB holes at three joins |
| Joins | No sample jump far above the cut's usual top | |
| Dark, flashing, frozen or repeated frames | None away from the two fades | A very still presenter trips "frozen": look at the source frames before calling it a hold |
| Cuts found against cuts intended | Only where the edit puts them | |
| Words | Two transcripts: every line, nothing fused, nothing added | Tags for laughs and beeps come and go between runs |
| Pace and pauses | 4.0 to 5.5 syllables a second; no pause inside a line over 0.95 s before the speed-up | |
| Lips | Changed shots read like the untouched shots beside them | Fails on some sentences and shot types |
| Every graphic | Frames from the final file at each graphic, looked at | Small frames show a wrong graphic, not a wrong digit on a prop |
| Shot starts against the last cut | Only the moves you meant | |

- **To learn whether a sound is in the cut, print its level every 50 ms across the
  moment.** A listening model missed a chuckle that measured at speech level four runs
  of four, and found the same sound in an older cut three of three. [1]
- **Never carry a check from an older cut into a claim about this one.** When only one
  layer changed, say which checks were re-run and which carry over.
- **Say so when a bar turned out to tell you nothing.**
- **Say how many frames you looked at and at what size.** Enlarge before deciding which
  of two neighbouring props a hand is on.
- Report in three parts: checked by machine, raised by review models and not confirmed,
  not checked. "Not checked" always includes playback by a person.

## Review models

- **Leads only.** One watching model reported frozen or reversed footage at four places
  and measurement found none. A picky pass listed nine mistakes: two were confirmed,
  five were not, two were known design. A listening model's "cut-off word" and "audience
  cheering" were both sounds at -50 dB.
- **Give them a file they can take.** The full cut fails on size. Use a small copy
  (640x480, 15 frames a second, about 7 MB) or the sound alone (a 6 MB WAV of 70 s).
- **Cold viewers test the message.** Ask with no brief: what is this, who is it from,
  what is sold, every price seen or heard, what to do next. Run it with sound and with
  no sound, on two model families. The no-sound copy shows what the pictures alone say.
- **A small copy misreads small things.** Asked where her hand landed, one model on the
  small copy named the wrong prop; three models on the full-size take, asked a neutral
  question, all named the right one. Two of four missed a price that was on screen for
  2.4 seconds. A miss is not proof a viewer would miss it. [1]
- **Ask neutral questions.** Describe what is in the frame and ask what happens; do not
  name the answer you hope for.
- **A model with no picture cannot know a line is an aside.** Tell it, or discount
  "flat" on those lines.

## Notes rounds

- **Quote the human's notes word for word with the time, read from a clock.** Times
  written from feel were 20 minutes out. Earlier notes stay in force until reversed. [1]
- **Turn the note into shots.** A note that the lips were worse at the beginning and
  better later pointed at the only three shots made by a different route. Ask what the
  shots named have in common before choosing a fix. [1]
- **A complaint about feel is a symptom.** Find the cause by measuring (see the table
  below) and list each cause with its fix.
- **Before replacing a take, list what the old one does besides the line:** a laugh, a
  look to the lens, where the hands go, what a screen shows. Carry each over or say it
  is going. A chuckle and a face both went with re-shoots and had to be asked back; the
  chuckle went because a prompt line written to calm the mouth also calmed the laugh,
  and nobody had decided that. [1]
- **Before proposing a re-make, re-read the log's earlier tests on that line.** One
  setting was tested, logged, then proposed again three days later as the fix, and most
  of a round of seven takes went on learning it twice. [1]
- **Quote the round first:** how many takes, what they cost, how long. When the plan
  changes mid-round, say so at once and say what was wrong with the first plan.
- **Change the layer the note is about and nothing else.** Praise for the picture means
  do not touch the picture.
- **Before a polish pass, give the plan in four lines** (sound, transitions, graphics,
  finish) and deliver against it. Say which part was dropped or did nothing.
- **Reject a re-shoot that is worse on the thing the note asked for.** Say what it cost
  and keep the cut unchanged.
- **To put a liked moment back from an old take,** join it to the new take in a small
  step and hand the edit one clip. Place the second take by matching the two sound
  tracks.
- **Deliver one pick.** Add a ready alternate only when the human's own trade is known
  and still open (calm mouth or matched lips), and keep the last approved cut as the
  fallback.
- **When asked what you think of the ad, answer about the ad:** the idea, the offer
  moment, the length, what is missing.

## When the note is a symptom

| The human says | Causes found | What fixed it |
| --- | --- | --- |
| "The mouth looks exaggerated" | The video model's talking mouth | Avatar picture from the take's sound on talk-only shots; state the lip-sync trade |
| "The lips do not match the words" | An avatar picture; or sound treated after the take and laid under an untreated picture | The take's own picture, re-timed to its sound |
| "Sounds like AI" | Announcer delivery; pace over 6 syllables a second; the whole cut sped past 1.25x | Forbid announcer delivery in the prompt; slow the sound; the human's ears decide, not a score |
| "Too fast", "rushed" | Syllables a second over the bar; no gap at the joins | Slow that line's sound to 0.9x; open the join |
| "There is a pause in the middle of the line" | The model added a pause | Cut it from the sound, and from the picture with a soft cut |
| "A word gets swallowed" | The model dropped the word's level and pitch | Raise that word 5 dB |
| "Feels shaky" | Frames dropped by an odd speed-up; freeze frames; lip-sync laid over talking footage | An output frame rate that shows each frame once; remove the rest |
| "A transition jars" | A dissolve under 0.4 s; a graphic across a transition; two takes on one plate cut together | Dissolve or clean cut; graphics out first; punch in or change angle |
| "The sound drops" | Fades at straight cuts; a take's head skipped; no room tone | Switch sound with the picture; keep take heads; room tone at the floor |
| "She touches the wrong thing" | An avatar model's own gesture | A take that already does the action |
| "A moment that used to be there is gone" | Lost when the take was replaced | The inventory before replacing; join the old moment back |
| "Feels generated", with no detail | Freeze frames, reversed footage, a wide mouth, announcer voice, texture that reads as type | Measure for each and list what you find |

## Final pass and posting

- **Before calling any cut final,** list every note still standing, by line and by shot,
  oldest included, and check the cut against each one. Then run the whole "Checks"
  table, decide for each line which word should land and measure the level and pitch of
  any in doubt, and read spend from the usage report against your tally.
- **A locked cut goes stale.** Between "final" and the post, search the team's chat for
  the offer's nouns and read the live page again. A product list changed the night after
  one lock. [1]
- Run the cold-viewer test on the finished file and measure it once more as a whole.
- **The first frame.** A fade up from black leaves a black first frame, which some
  platforms show as the still. Name a cover frame.
- Post with a tagged link so clicks can be counted, and keep a copy of the file
  somewhere other than the generation tool.
- Platform length, size and caption rules were not checked on either spot. Check them
  for the platform in hand.

## The delivery note

Short, in this order:

1. The result in one line, the new link, and the fallback link.
2. What changed, as a list the human can strike. Anything added unasked goes under its
   own heading so it can be struck.
3. The measurements against the bar, with the old number beside the new one and an
   untouched shot for scale.
4. What comes with it: every trade and side effect, including shots that moved.
5. Not checked. Always includes playback by a person.
6. Spend for the round.

## Money

- **Quote each round before running it:** how many takes, what they cost, how long.
- **The first cut was about a quarter of total generation spend** (30% and 22%). Notes
  rounds were the rest.
- **At least a fifth of the spend bought takes and tests that are in no cut** (counted
  on the rounds where the log split it). The largest single items: takes overtaken by a
  price change, a bake-off of mouth routes, and re-makes that repeated a logged test.
  [1]
- **Relative prices on those spots:** a talking draft take cost 20 to 50 stills; the
  same take at full resolution five to six times the draft; an avatar take about a third
  of a talking take per second; a transcript or a review pass about a still or less,
  except a pass asked to list everything wrong, which cost four times its quote; renders
  and code steps nothing. Read today's prices before quoting.
- Read spend from the tool's usage report and keep your own tally by round, split into
  "in the cut" and "not in the cut". The agent's own usage is not in these numbers.
- Before proposing a paid service, read its price on its own page that day and check
  what the company already runs. Fix the bar for "free" or "works" before searching.

## Clearance

Raise these at the brief, run `launches/claims-clearance/SKILL.md` before anything is
public, and keep the cut internal until they close:

- Third-party logos: written permission
- Colleagues or customers on screen: their agreement
- Sensitive phrasing: editorial sign-off
- Prices and offers: confirmed by their owner, with an end date for any limited-time
  line
- Any claim on screen that is not on the live page
- Private messages (a customer community, a team chat) are never quoted in an ad without
  their authors' agreement; write invented ones with no names

## The production log

One log per video, in the project's own workspace and not in this repository, updated
before every reply that delivers a cut. It is what lets another agent take over. It
holds:

- Current cut: link, length, size, frame rate, loudness, status, who has seen it; every
  earlier cut with its link
- The human's direction in force, quoted with times
- What is in the cut, shot by shot, with lines and times
- How it is built: inputs, settings, where each file lives
- Each bar, when it was written, and the result against it; said by review models and
  not confirmed; not checked
- Known flaws, and what was added without being asked
- What is on screen on the human's word only; open items and who owns each
- Spend by round
- What was learned, to bring back into this file

## Dependencies

- `foundation/marketing-os`
- `craft/compound-copywriting/references/video-treatments.md` (script and treatment)
- `craft/art-direction` (look, references, brand artwork)
- `launches/claims-clearance/SKILL.md` (before a public release)
- `foundation/marketing-os/references/learning-loop.md` (when a production teaches
  something new)

## Quick checklist

- [ ] Fixed and open items written down; every exact value inventoried; numbers
      confirmed locked
- [ ] Script, shot list, character and plates approved before any video take
- [ ] A route chosen for each shot; both mouth routes shown on one line and the trade
      chosen by the human
- [ ] No logos, prices or type in generated footage; replaced areas flat green
- [ ] Each take checked for words, timing, pitch and hands before it enters the cut
- [ ] Each take's own sound is the voice; any treated sound has its picture treated the
      same way
- [ ] Output frame rate shows each source frame once; no freezes, no reversed footage,
      no dissolve under 0.4 s
- [ ] Bar written with the clock time before measuring; finished file measured against
      it
- [ ] Review-model remarks measured before acting; cold viewers asked with and without
      sound
- [ ] Before replacing a take: what else it does, and the log's earlier tests on that
      line, re-read
- [ ] Delivery note: link, fallback, changes to strike, numbers old and new, trades, not
      checked, spend
- [ ] Clearance closed; offer re-read against the live page; cover frame named; file
      copied elsewhere
- [ ] Production log updated before the reply
