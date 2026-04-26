# Demo Video Script (90 seconds)

## 0:00 - 0:10 | Hook
Voice: "A guest falls in a hotel hallway at 2 AM. CCTV records it. No one watches. Help arrives too late."
Visual: Black screen with countdown timer. Real CCTV fall clip (licensed).

## 0:10 - 0:25 | Problem
Voice: "Hotels run hundreds of cameras. Staff cannot watch them all. Vital seconds are lost between incident and response."
Visual: Grid of CCTV feeds, only one flashing red.

## 0:25 - 0:50 | Solution walkthrough
Voice: "IncidentLens watches every feed with Gemini Vision. Under 5 seconds from detection to responder alert."
Visual:
- Dashboard with 6 camera tiles
- Fall event fires → red banner
- Click incident → side panel shows Gemini brief
- Phone screen shows push notification
- Responder brief: WHAT, WHERE, PRIORITY

## 0:50 - 1:10 | Technical depth
Voice: "Gemini 2.0 Flash for vision. Firestore for realtime. Privacy by default — faces blurred before any network call."
Visual:
- Architecture diagram (animated)
- Before/after face blur demo
- Latency HUD on dashboard

## 1:10 - 1:25 | Impact
Voice: "Faster help saves lives. IncidentLens aligns with SDG 3 and SDG 11 — safer hospitality spaces."
Visual: Metric tiles — "3.8s avg detection", "6 incident types", "0 raw frames stored".

## 1:25 - 1:30 | CTA
Voice: "IncidentLens. Eyes on every camera, always."
Visual: Logo + GitHub URL + live demo URL.

---

## Recording checklist
- [ ] Book quiet room
- [ ] OBS Studio + webcam mic
- [ ] 1080p screen record, 30fps min
- [ ] Sample CCTV clips ready in `sample_data/clips/`
- [ ] Dashboard pre-seeded with 6 cameras
- [ ] Gemini API warm (first call is slow — do a warm-up call before recording)
- [ ] Closed captions exported as .srt
