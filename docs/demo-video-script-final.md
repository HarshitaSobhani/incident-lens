# Demo Video — Final Cut Script (90 sec)

Target length: **90 seconds**. Final cut length allowed: up to 3 min for Phase 1.

**Voice:** Harshita. Confident, even pace, ~140 wpm. Record in quiet room, pop filter, Audacity noise-reduce.

**Visual style:** Dark control-room aesthetic. Fast cuts between screen capture and overlay text. Keyboard keystrokes muted.

Note: The cuts below are timed for a 90-second edit; your final video may run up to 3 min. Extend demo section if you want to show more incident types. Each scene has an onscreen title shown briefly at the top-right.

---

## Scene 1 — Hook (0:00–0:08)

**Visual:** Dim hallway CCTV clip. Person walks, stumbles, falls. Timestamp overlay: `02:14:37 AM`. Clock ticks audibly.

**Voiceover:**
"Two fourteen in the morning. A guest falls in the hallway. No one is watching."

**On-screen text (lower third):** *Average hotel incident response: 4 to 9 minutes.*

---

## Scene 2 — Problem (0:08–0:22)

**Visual:** Zoom out to a 16-tile CCTV wall. All feeds running. Night shift staff visible in background, distracted.

**Voiceover:**
"Hotels run hundreds of cameras. Staff cannot watch them all. Fires spread. Medical emergencies escalate. Help arrives late."

**On-screen text:** *Cardiac arrest survival drops 10% every minute.*

---

## Scene 3 — Solution reveal (0:22–0:32)

**Visual:** Black screen. Logo fade in.

**Voiceover:**
"IncidentLens. Gemini watches every camera. Sub-five-second alerts."

**On-screen text:** Logo + tagline "Eyes on every camera, always."

---

## Scene 4 — Live demo (0:32–1:10)

**Visual:** IncidentLens control room dashboard, full screen. 6 cameras in grid. Alert feed empty on the right.

**Voiceover at 0:32:** "Here is the control room. Six live feeds."

**At 0:38:** Fall scenario plays on "Corridor 3F West" tile. The tile border flashes red.

**Voiceover at 0:38:** "A guest falls. Detection in under four seconds."

**At 0:42:** Alert appears in sidebar: FALL | 3F West | 87% confidence.

**Voiceover at 0:44:** "The alert hits the sidebar. Staff phone pushes a notification."

**Visual at 0:45:** Phone mockup (PIP) shows push notification.

**At 0:50:** Click alert → incident detail screen.

**Voiceover at 0:52:** "Gemini writes the responder brief. What happened. Where to go. Priority action."

**Visual at 0:53:** Responder brief highlighted. Three short lines.

**At 0:58:** Click Acknowledge → status changes. Hit Resolve → tile returns to normal.

**Voiceover at 1:00:** "Staff acknowledges. Responder dispatched. Incident closed with an audit trail."

**Second example at 1:04:** Kitchen fire clip fires on another tile. Red critical banner. Brief cut.

**Voiceover at 1:05:** "Fire in the kitchen. Critical severity. Same flow."

---

## Scene 5 — Tech & privacy (1:10–1:22)

**Visual:** Architecture diagram animates in. Arrows trace the flow.

**Voiceover:**
"Gemini 2.0 Flash for vision. Firebase Firestore for realtime. All on Google Cloud."

**Visual cut at 1:16:** Side-by-side before/after face blur on a sample frame.

**Voiceover at 1:17:** "Faces are blurred at the edge. No raw guest frames leave the device. Privacy is on by default."

---

## Scene 6 — Impact (1:22–1:28)

**Visual:** Three metric tiles slide in.

- `3.8s` average detection-to-alert
- `8` incident types supported
- `0` raw frames stored

**Voiceover:**
"Faster help. Safer guests. Built for Sustainable Development Goals three, eleven, and sixteen."

---

## Scene 7 — CTA (1:28–1:30)

**Visual:** Logo, GitHub URL, live demo URL on dark background.

**Voiceover:**
"IncidentLens. Built with Google AI."

---

## Recording checklist

- [ ] Pre-warm Gemini API (do one detection call before recording)
- [ ] Seed Firestore with 6 demo cameras
- [ ] Queue 2 sample CCTV clips: fall + fire
- [ ] Dashboard open on 1080p monitor
- [ ] OBS scene: main display + webcam PIP (bottom right) for personal touch at CTA
- [ ] Record voice separately, overlay in post (better SNR)
- [ ] Export: 1080p, H.264, 30fps, under 100 MB
- [ ] Add closed captions (YouTube auto-caption + manual fix)
- [ ] Upload to YouTube as Unlisted, grab link for submission

## Post tools

- **Editor:** DaVinci Resolve (free) or CapCut
- **Audio:** Audacity for noise reduction
- **Motion:** Built-in Resolve Fusion for diagram animation, or simple keyframe text in CapCut
- **Royalty-free music bed:** YouTube Audio Library > "Tense Drama", low volume under VO
