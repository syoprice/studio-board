# Jetpack
Repo: syoprice/playables-studio · games/jetpack · branch jetpack-prototype
Working title only. Prototype v0.23.0 (6 Dec 2026). Guideline: sticky (playbook 5.2). Sound style: cute and playful.

## Next
- Decide: Cleddau pickups #art — v0.21.0 trial in the build config. Judge the coin at speed, where the Cloud Cache sits (auto or hand-placed per level) and its 10-coin reward. Keep or drop (delete pickups.ts, the two glbs, art/pickups and the PICKUPS lines).
- Decide: Meadow pilot or classic #art — v0.19.0 trial in the build config (Meadow pilot model). Judge frame rate with four racers on phone and iPad, how it reads at racing distance, the stand-to-fly change. Keep: drop the classic shapes from the Locker for good. Drop: delete meadow.ts, the glb and the MEADOW lines (STATUS v0.19.0).
- Rework upgrades so every level helps #blocker — Autopilot: Thrust III gives nothing, Handling III is slower on Meadow Cup. Proposal: thrust raises top speed, handling steadies, percentage steps, pipeline check. Waiting for a yes.
- Tune base settings per device type by playing #polish — Build config: fly as phone / tablet / computer, Copy settings, send to Claude for DEVICE_TUNE.
- three.js in its own file, cached between updates #tech — It is 656 KiB of the 795 KiB main file; still over YouTube's 512 KiB per-file guidance. Needs a vendor-script step in the pipeline and an iPhone/iPad check.
- Coin, coins-counting and upgrade sounds #audio — ElevenLabs prompts given 3 Dec.
- Tune racer times and catch-up on all four levels by playing #polish — Medals set from autopilot times (L1 38/45/58, L2 50/59/72, L3 52/61/75, L4 62/72/86).
- Name and look the racers #art — Bo, Sia, Goldie are placeholders.
- Background music #blocker — Playgama 3.3.1: the game needs background music as well as sound effects. A Suno track, streamed like Clean Sweep's.
- Name check #blocker — "Jetpack" is a working title. Check web, app stores and UK IPO classes 9/41/42 before any public build.

## Doing
- iPad play very jerky with the Meadow pilot on #bug — v0.21.2 makes the Meadow pilot much lighter (bone maths, shared skeleton, shared geometry); waiting on an iPad check
- Menu part 2: unlock moment, results and pause in the new look, menu sounds, card art for levels 2-4, course fly-past #art — Part 1 shipped in v0.16.0.
- More courses with rising difficulty #blocker — Level 1 (Meadow Cup) is in as a grey-box; more levels to come. Playgama 3.1.2 wants increasing difficulty.

## Backlog
- Tune the kit perks by playing (numbers in kits.ts); decide how kits are earned (with the upgrade rework) #design
- Sounds for the kits: coin-pull ting-ting, buzz burst, Hotshot sputter, glide whoosh (ElevenLabs) #sound
- Camera passes through the start grandstand for a frame just after take-off on level 1 #bug
- Final level card art #art — v0.18.0 cards use placeholder painted art (swap: art/cards-source/<id>.jpg, then tools/card_art.py). Licence recorded (ChatGPT, OpenAI terms: user owns output).
- Gamepad support #tech — Left stick steers, right trigger / A thrusts, Start pauses; on when a pad connects. First check YouTube's and Playgama's frames allow the Gamepad API. Parked 4 Dec.
- Smoother keyboard steering #polish — Keys snap to full steer; ease in over ~0.2 s so a tap gives a small correction.
- Jetpack class upgrades and reward unlocks for helmets, suits and packs #tech — Packs are looks-only today; ties into reward step 3.
- Level 2 (Over the Farm) runs about as long as level 3 #polish — 59 s vs 61 s; trim if it feels like a step back.
- Show a flow score in the level plans tool #tech — Scratch scripts in the session scored routes (line-following %, landmarks on turns); move into the repo if more levels are planned this way.
- iPad has no sound (old iPad, iPadOS 17.7.11) #blocker — Parked 3 Dec. Sounds load (10/10) but session stays 'auto'. v0.11.4 adds a Test sound button and a fuller sound line: read it, and compare Clean Sweep, a YouTube video, Safari vs the Claude app.
- Decide: keep level 2's world, trim level 1 #tech — Level 1 kept for comparison for now.
- Level 1 art pass in the sports-event look #art — Replace the grey-box: ground stripes and fields, a river under the bridge, crowd, banners, better gantry and stands.
- Point-to-point course for a later level #later — Agreed: loops first; point to point later.
- Reward system step 3: more packs (Racer, Glider, Lifter) with their own upgrades, cosmetics for coins, daily first-race bonus, rewarded 'double coins' #tech — Step 1 done in v0.13.0.
- Interstitial ads between races #blocker — Playgama 2.1.2. The shell already pauses sound and play around ads.
- Tutorial / onboarding: check on a phone #blocker — v0.14.0 has first-race tips and the guide line on level 1. Check they teach by playing (Playgama 3.1.3) and tune wording and timing.
- Star box visuals #polish — "Box needs some work."
- Tune stars on device #polish — Is 2 s per star right? Is the third star too far out?
- Camera collision #polish — Stop the camera clipping through pillars and hills.
- Billboards with placeholder art #polish — On the whiteboard; could later carry in-game ads.
- Music vs the silent switch inside YouTube #tech — Music played as media ignores the iPhone switch; check before YouTube certification (Clean Sweep too).
- Merge jetpack-prototype into main #tech
- Playful countdown set (marimba or bubbly blips, rising GO) #audio — Current beeps are more clinical than the cute style.
- Boost as its own unlock (meter, button, upgrade) #later — Agreed 3 Dec: after the basics.
- Tune hazard rules per difficulty (e.g. Hard: any touch sinks) #later — All three skim for now.
- Lava or other hazards on later levels #later — Hazard rules are per kind; add look and sound.
- Async ghost races against other players #later — Ghosts already run on the deterministic sim.
- Live multiplayer races #later

## Done
- Flight kits with behaviours: Bumbleboost Buzz Burst, Kestrel Glide (button + G), Hotshot Hot Start, Magpie Coin Pull; Flight kit row in the Locker #design — v0.23.0
- Cloud Cache restyled: glass rainbow cube, glow and sparkles around the spinning coin #art — v0.22.3
- Cloud Cache coin spins (model's own animation) #art — v0.22.2
- Finish screen: Upgrades, Locker, Menu as icon tiles instead of text links #menu — v0.22.1
- Finish screen restyled after the celebration designs: pilots on the pad, place pill, ticket card, Fly <next level> #menu — v0.22.0
- Star boxes taken out of the races #design — v0.21.3
- Cleddau pickups trial: new coin model, Cloud Cache bonus (10 coins) on each course #art — v0.21.0
- Racers missing in v0.20.0 (only name tags showed): fixed, now tested #bug — v0.20.1
- Pit Shop gear for the Meadow pilot: Hotshot, Skipper, Bumbleboost jetpacks; Comet, Kingfisher, Firefly helmets; Locker picks, racers wear gear #art — v0.20.0
- Meadow pilot's head no longer floats above the body near the ground #art — v0.19.6
- Meadow pilot's head stays level (no tilt after a dive, pack no longer into the helmet) #art — v0.19.5
- Meadow pilot looks ahead in a dive; head and pack kept clear #art — v0.19.4
- Meadow pilot: pack no longer merges into the helmet when leaning forward #art — v0.19.3
- Meadow pilot leans back when pulling back; legs, arms, helmet and hover bob move with the flight #art — v0.19.2
- Meadow pilot a size up (2.0 m standing; flames unchanged) #art — v0.19.1
- Meadow pilot trial behind a build-config switch (recoloured per look, flames on exhaust bones, LiftOff by height) #art — v0.19.0
- Pause screen: Restart level and Back to menu #polish — v0.18.3
- First Flight's last rings lifted out of the ground (rings stay 3 m+ off the field) #polish — v0.18.2
- Learner plates on your jetpack on level 1; card art licence recorded #polish — v0.18.1
- Level card pictures (painted, easy to swap), store screenshots in art/screenshots #art — v0.18.0
- Podium celebration for 3rd place or better; "Course complete!" with coins otherwise #polish — v0.17.2
- Gentler mouse steering on computers: longer drag for full steer and a steering curve, per device type #polish — v0.17.1
- Base settings per device type (phone, tablet, computer), editable in the build config with shipped and upgraded values; menu coins refresh after buying #tech — v0.17.0
- Smoother level carousel: no 3D drawing under the menu, transform-only card sizing #polish — v0.16.1
- Menu part 1: level carousel, course overview drawn from level data, settings sheet, DEV build-config button (stripped from release builds) #art — v0.16.0
- Phone preview showed block pilots after the model split; fixed, and every game's preview is now checked for missing files #tech — v0.15.1
- Pilot model split out of the main file into models/pilot.glb (main file 1,088 to 795 KiB, 72% of budget) #tech — v0.15.0
- Pause button pushed off the screen on phones and tablets once the race HUD filled up #polish — v0.14.3
- Ghost of your best run hidden on levels with racers (kept on test levels, still recorded) #polish — v0.14.2
- First Flight's coins between every other pair of rings, none off the start line #polish — v0.14.1
- Easier opening levels: First Flight, Over the Farm, River Run in the Meadow Cup valley, routed along its lines; Meadow Cup is level 4 #blocker — v0.14.0
- Bronze unlocks the next level, unlock line and Next level button; test levels behind a switch #tech — v0.14.0
- First-race hints, configurable per level: text tips and a forced guide line #polish — v0.14.0
- Reward system step 1: coins every race, coin trails, Starter pack upgrades (Thrust, Lean, Handling x3), results with near miss and next-upgrade bar #tech — v0.13.0
- Starting line: chequered, behind the start circle, four slots evenly spaced (Goldie, Sia, you, Bo) #art — v0.12.1
- Rival racers on level 2: Bo, Sia, Goldie are the medals; place on HUD; catch-up; per-level unlocks (off for now) #tech — v0.12.0
- Crowd at the finish (applause, cheer, big cheer by result) and a skimming loop #audio — v0.11.2
- Splash sound: comedy belly-flop #audio — v0.11.1
- Water hazard: skim the surface, sink deeper and get rescued to the bank (3 s, clock running) #tech — v0.11.0
- Fixed flicker where the river meets the lake #art — v0.10.3
- Cleared the river mouth (hedge, reeds, trees) #art — v0.10.4
- Level 2 bridge joins the lane: ramps, deck, parapets, piers; gate kept underneath #art — v0.10.2
- Trees, tents and hedges solid; grandstand polished (tiers, crowd, sponsor boards, roof) #art — v0.10.1
- Level 2: Meadow Cup with a structured world (road, river, hedged fields, woods, farm) #art — v0.10.0
- Touchdown sound: springy cartoon bonk #audio — v0.9.4
- Every touchdown mid-race adds 2 s (not the finish) #tech — v0.9.3
- Countdown sounds: beep on 3, 2, 1 and a GO (ElevenLabs) #audio — v0.9.2
- Meadow Cup scenery: lake and barn with silo in the middle of the loop #art — v0.9.1
- Levels: prototype kept as level 0; level 1 Meadow Cup loop with pylon gates, hill and bridge #tech — v0.9.0
- Pylon gates designed as the ring's sibling (same orange tube on banded pylons) #art — v0.9.0
- World look agreed: sports event; course layout rules (hub start/finish, sections round features) #art — v0.9.0
- Grey-box prototype (three.js + TypeScript) #tech — v0.1
- Pilot models, figures, sizes and locker #art
- Guidance by difficulty: brackets, guide line, edge arrow #polish
- Stars in boxes (no landing needed); boost gates parked for later levels #polish
- Thrust sound from ElevenLabs, seamless loop #audio
- Silent switch handled per platform (respected on YouTube) #tech — v0.8.2
- Dropped the cut-off sound; gentler thrust release #audio — v0.8.3
