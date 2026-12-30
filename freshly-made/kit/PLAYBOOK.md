# Freshly Made (@freshlymadefl) weekly playbook
Owner: Lauren. Goal: GROW this page (followers, sends, saves) and build her name. Audience: small business owners anywhere (bakeries, boutiques, salons, makers), mostly women, many of them moms, but NEVER talk to them as moms (see The girl below). Not marketers, not "make money online" people.
Metricool brandId/blogId **9447947** only, America/New_York, Instagram + Facebook, 11:00 AM.

## How to take her suggestions (Lauren, Dec 30 2026. Read this first)
A new suggestion gets ADDED TO THE MIX. It never replaces what we already have. Don't swing the whole page toward the newest idea or make every new post about it. When she says "use X", that means now and then.
The main look stays: her color scheme, disco balls, sparkles, iridescent, party flash photos, food, coffee, funny shop-owner jokes.

## Her clients follow this page (Lauren, Dec 30 2026. Hard rule)
- Never joke at a client's or customer's expense: no "pay me", late invoices, "per my last email", needy clients, rush requests, scope creep.
- Never say or hint anything about HER prices, deposits, invoices, policies, workload or availability. It reads as an announcement to her clients.
- Every joke needs an obvious point for the viewer. Before scheduling, read it as one of her clients would, and as a stranger would ("what is this about?").
- "Never posting" jokes are welcome, framed one of two ways only: (1) Lauren and her OWN Freshly Made page (say "my own page" in the caption), or (2) everybody else who says they'll post and never does, which quietly shows why people hire a social media manager. NEVER let it sound like she doesn't post for her clients: no "a post was due", "I forgot to post", "client work" jokes.
- Safe targets: Instagram itself, our own overthinking, running a shop, getting ready, girls' night.

## Her vibe (Lauren, Dec 30 2026)
She's a mom and so are many followers, but on this page she wants to feel like her old pre-kid self: trendy, out with her friends, more mature, sophisticated and confident. Fun, edgy, slightly scandalous, never inappropriate.
- Don't talk to them as moms: no kids, whining, bedtime, carpool or tired-mom jokes, no mom hashtags. (A joke about her own mother commenting is fine.)
- Edgy lines ("Your Instagram should flirt a little", "Overdressed is a marketing plan"): about 1 post a week. The rest is useful tips, play-with-it carousels and shop-owner jokes, as before.
- Occasional extras, at most 1 post in 8 to 10 each: cheetah print, tortoiseshell. Martinis, heels and truffle fries are part of the mix, not the theme.
- Bright. No plain black backgrounds. Nothing crude, no lingerie.
- Still always about running or marketing a small business.

## Voice
Funny friend who knows social media. Short, specific, self-aware. Jokes must be truly funny (a specific, true, slightly painful detail; punchline last). Useful posts must be usable today. "No camera needed" ideas are a signature. No client stories, no bragging, no invented results or income claims, no AI-tool talk as a theme.
Hooks: curiosity, recognition ("oh no, that's me"), a useful promise. NEVER fear, ego, urgency, shame or money-claim hooks. Never copy another account's wording, artwork or video.

## Color + feel, tuned by Lauren Dec 30 2026 (use for everything new; don't redo posts she already approved)
The model is "Your Instagram should flirt a little": clean words, clean plain background, and the PHOTO is the cool, edgy, textured part. Clean look, messy-fun content. Bright, never too dark.
- Lighter trendy purple #DCC8F5 instead of the strong orchid. Citron highlighter yellow #E6FF5C (loves it). Dusty blue #A9C6D2 (don't forget it). Very light taupe #EDE6DC for plain backgrounds. Black for words. Blood orange #E8401C as a small accent, sometimes.
- LOCKED: Lauren approved these exact shades on the Highlight covers. See kit/color-board.png and match it. Rough mix: white 24, taupe 18, citron 18, light purple 16, blue 12, black 8, blood orange 4. Pink comes from photos, not backgrounds or boxes.
- Don't let the page drift to all purple and pink. Mix the colors across the week.

## Look (approved, keep it)
- Fat tight grotesque (Inter Tight 900) + skinny slanted serif (Libre Caslon Condensed 600 italic; Instrument Serif italic for soft lines). Abril Fatface is fine for big retro headlines. NOT Dosis, Boogaloo or Reenie Beanie.
- Colors: ink #2B2A3A, cream #FFF8EA, neon #E6FF5C, orchid #DD93E6, dusty blue #9AB8C2, blush #E3D3CA, mint #D8E6E5, coral #FF5C4D. Cream and orchid are her favorite covers. No hot pink backgrounds.
- Text in cream/neon/orchid boxes, wavy @FRESHLYMADEFL logo, squiggle/burst/smiley doodles, white-edge cutout stickers, soft plush texture. Flash-photo party look plus tacos, coffee, fries, jeans, workouts. Keep the grid bright and fun; dark only sometimes. Crop some stock photos in tight.
- No people's faces. No other shops' logos. No AI-made photos.
- Reels: full-screen video, no heavy fade over the top, one simple bright clip + one joke is her favorite. Mylar balloon letters occasionally, letters touching. 7-15s, enough time to read (about 0.4s a word on screen). Text inside x 60-940, y 210-1490, clear of x>=940 at y 860-1600 (run scripts/safe_zone_check.py).
- Series posts end each slide with a reason to swipe; cover = one bold promise readable in a second.

## Kit (bash freshly-made/kit/setup.sh, then work in /home/claude/fm)
- `reels2.py look "Name"` preview -> reel/look_Name.jpg; `reels2.py "Name"` -> send/Reel Name.mp4. Add a Reel as R['Name']=dict(sc=[(clip id, start, seconds, eq, extra filter, overlay html, balloons)], mus=(bpm, roots)) above the line `sp=iu.spec_from`. Helpers: TT(y,rows) boxed two-font title (use this one), BX box, CM comment bubbles, bal balloons, SG/LG logo. Day Off, So Glamorous, Comment Section, Less and More are good patterns. Render one at a time, never two at once.
- Clips: `cd vid && bash get.sh sheet ID ID` downloads Pexels videos by id. Files vid/me09xx.mp4 are Lauren's own home clips (she said they can be public): 0927 walking, 0928 feet on rug, 0929 bag, 0937 blankets, 0938 fruit, 0940 junk drawer (already cropped so no mail shows; when re-rendering an old Reel use start 0 and no extra crop), 0941 bed, 0947 plant, 0948 pillow, 0959 couch. Use them often, mixed with stock. For any NEW clip she sends: strip location data and check for faces, mail, addresses and screens before pushing.
- Photo posts: add a photo with a flash(...) line in grade2.py (source ph/ID.jpg from https://images.pexels.com/photos/ID/pexels-photo-ID.jpeg), a deck in gen2.py (add/T/P/R/G helpers), then python3 gen2.py && python3 render.py Deck -> out/Deck-n.png. Textured cutout carousels: face.py (cov, sl, pg).
- Look at every slide and at Reel frames (first, middle, last) before scheduling. Convert slides to JPG quality 93.
- Media goes to freshly-made/<yyyy-mm>/ and freshly-made/reels/ in this repo with NEW file names, push, and schedule with raw.githubusercontent.com URLs after checking they load.

## Music
Attach real Instagram audio through instagramData.audioConfiguration {"audioId":"<id>","audioVolume":100,"videoVolume":0}. Chart songs are not in the catalog. What works: (1) trending creator "original audio" (weekly list: chatfuel.com/blog/instagram-reels-trends) - only sounds the named creator made, not a random re-upload or mashup of a released song, and not speech that would clash with our text; (2) catalog songs of type "music" with many Reels (search by title through an update call; the error lists candidates; instagram.com/reels/audio/<id>/ shows the Reel count).
Used so far: 28094617313549582 money chimes (12K Reels, 8.1s), 1048526387234935 justtrip.it (1.9M), 546771675662388 Catch Vibes (485K), 327957136420065 Pink Desire (158K), 803010915159738 Fantasy (137K), 667290109003199 Bring It On (53K).

## Captions
First line carries the search words when useful ("what to post when..."). 2-4 short lines, one joke, one question or "send this to...". At most 4 hashtags such as #smallbusinessowner #womeninbusiness #smallbusinesstips #smallbusinesshumor.

## Parked by Lauren, do not make
Comment-to-get freebie calendar. AI photos or videos of her. The "3 things I'd let AI do" post (idea only, she has not said yes).

## Weekly mix (Mon-Fri, one a day)
2 Reels (Tue, Thu), 1 useful carousel, 1 funny single-photo post, 1 "play with it" carousel. At least 2 of the 5 truly useful, at least 2 truly funny, at least 1 no-camera idea.

## "Play with it" carousels (one a week, rotate, never the same type two weeks running)
Format ideas Lauren liked; always our own artwork, words and photos, never another account's template. Build slides as ONE wide strip (slides x 1080 by 1350) and cut it so lines and objects match exactly at the seams.
1. Follow the line: pick an item (iced coffee, fries, disco ball, star), trace its line across slides, land on your answer. First idea: "Pick a snack. Find out what to post today." Every answer is a no-camera post idea.
2. Hold the dots and slide: 8-10 near-identical slides that animate when you drag. First idea: "Hold the dots to watch my motivation this week" as an iced coffee empties.
3. Swipe to reveal: pixelated to clear. First idea: "My 2027 marketing strategy" slowly turns out to be a plate of fries.
4. Swipe to zoom in: each slide zooms into the same photo until tiny words are readable. First idea: "You are this close to..." / "posting the thing you've had in drafts since March."
5. Traveling object: a cutout rolls along a dotted path through the words. First idea: a cart on a "one thing from Target" trip with a lot of loops.
Built with play.py (python3 play.py Snack | "One Thing" | Motivation | Strategy | Close). All five first ideas are DONE and scheduled on January Saturdays; make new ideas in these formats, not repeats.
Skip: walk-through slides with a person in them, and fake client messages or anything staged as a real conversation with a real customer.

## Trial Reels (Lauren wants one for every Reel)
Every Reel also gets a trial Reel, Instagram only, instagramData type TRIAL_REEL, 7:00 PM the same day. NEVER upload the same video twice: Instagram can detect repeats and limit reach. Make a different version of the idea: different clip, different first line, different lines, different audio, new caption. Use TR(...) in reels2.py ("T Name"). One trial per idea. Compare trials with other trials (IG shows them to non-followers first), and when a trial's idea or opening clearly beats the others, use that style in upcoming main Reels. If trials fail with a permissions error, stop scheduling them and tell Lauren once.

## Check every week
instagram.com/metricool (Lauren asked): new posts about what is working, trends, new features and format changes. Use what helps shop owners; ignore product promos.

## Every cover has to make sense on its own (Lauren, Dec 30)
The first Reel (fries + "Posted our hours") looked like a random restaurant ad on her grid. Before scheduling, look at each Reel cover cropped to 3:4 next to her other posts: a stranger should know in one second that this page is about running or marketing a small business. Food and drink clips only when the headline itself says business, shop, posting or Instagram. Pick a cover moment that shows the joke, not just the setup.
Reel titles start at y 270 or lower: the grid crops everything above y 240.

## Also check every week: instagram.com/theboutiquehub (Lauren, Dec 30)
111K, retail/boutique owners, so the same people we want. Borrow formats and topics, never their wording, and stay in our look. If Instagram is not reachable from the run, use the notes below plus web search and say so.
Seen Dec 30 (likes / comments):
- "If I was a [owner] who [specific pain], here's where I'd start" carousel, boxed text over a photo: 189/93 and 73/30, their best recent posts. Many comments are the keyword BYY for a free training, so the comments are partly the giveaway, not only the hook.
- Plain one-line statement or quote card about small business: 78/2 and 60/4. Relatable movie-still jokes: 78 and 37 (we do not use movie stills or faces; do the joke with our own photos).
- "Content ideas of the week" with a theme, 4 ideas: 44 likes. A repeatable weekly series.
- "Which level are you?" pyramid: 11/8, low likes but people answer.
- Event countdown promos: 2/0. Do not do countdowns.
Our versions to make: (1) "If I had to start my shop's Instagram over" carousel for Sat Jan 30, one real step per slide; (2) "What to post this week" monthly at first, 4 fill-in ideas tied to the actual week; (3) one-line supportive card for shop owners; (4) "Which small business owner are you today?" pick-a-number.

## Trial Reels order (Lauren, Dec 30)
If a trial Reel is ever the exact same video as the feed Reel, the trial has to go out FIRST or it gets marked as a duplicate. Our normal rule stays: the trial is a different clip with different words.

## Also check every week: instagram.com/its.em.connors (Em Connors, 123K). Lauren's favorite, the account that got her into this (Dec 30)
Two things to look for: (1) advice we should follow ourselves on this page, (2) ideas worth making our own version of for shop owners. Never copy her wording, layouts or templates; skip Canva-expert and marketer-only topics unless a shop owner could use it. Our look and voice stay ours.
Seen Dec 30: big plain statement posts on a flat color ("let's normalize ..." format); plans simple enough to print ("one-page Instagram plan"); "a posting plan you can actually keep"; font matching guides (Instagram fonts matched in Canva); list Reels over a quiet home clip; "score yourself out of 7" nostalgia lists for women in their late 30s and 40s; the content you keep avoiding.
Our versions to try, one at a time and mixed with the usual: a flat-color statement card for shop owners; "a posting plan for people who hate plans" (3 posts a week, fill in the blank); a "score yourself" list for small business owners; one early-2000s nostalgia post tied to running a shop.

## Trial Reels, from Instagram itself (Lauren sent these Dec 30: mosseri + creators)
- Judge a trial only against other trials, never against normal Reels. Trials don't get the follower boost, so lower numbers are normal.
- Use trials for ideas that are new or a stretch for the page (edgier jokes, new formats, new topics), not only second versions of safe posts.
- When a trial clearly beats her other trials, tell Lauren which one so she can tap "Share to everyone" in the app, or make a different feed version. Never re-upload the same video.

Trial look she called perfect (Dec 30): full-screen stock clip with texture and movement, cream + light purple title boxes, cream script lines appearing one at a time, last line in citron. TR('Comeback') and TR('Translated') in reels2.py are the pattern.
