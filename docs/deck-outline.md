# Deck Outline (fills official template)

1. **Title** — IncidentLens | CCTV incident detection for hospitality emergencies | Harshita, GLS University, Ahmedabad | Track 2: Rapid Crisis Response
2. **Problem statement** — Hotels face sudden emergencies; CCTV sits unwatched; response lag kills. Stat: cardiac arrest survival drops 10% per minute of delay.
3. **Target user** — Hotel security, front desk, responders. Secondary: guests.
4. **Solution overview** — Gemini Vision watches every feed. Detects 8 incident types. Sub-5-second alert. Privacy by default.
5. **Architecture** — Diagram. CCTV → sampler → face blur → Gemini → Firestore → dashboard + push.
6. **Tech stack** — Gemini 2.0 Flash, Firebase Firestore + FCM + Hosting + Auth, FastAPI on Cloud Run, Flutter Web, OpenCV.
7. **Key features** — Multi-camera grid, realtime alerts, Gemini responder brief, ack/resolve flow, face blur, latency HUD.
8. **Demo** — Screenshot grid. Live URL.
9. **AI integration depth** — Structured JSON output, confidence gating, two-stage prompting (detect → brief), conservative bias.
10. **Privacy & safety** — Face blur edge-side, no raw frame persistence, Firestore rules, audit trail.
11. **Impact + SDG** — SDG 3, 11, 16. Faster response = fewer deaths + fewer escalations.
12. **Scalability** — Cloud Run autoscale, Firestore sharding, Vertex AI path at scale.
13. **Roadmap** — IoT sensors, multi-camera spatial fusion, on-device quantized model, insurance integration.
14. **Competitive diff** — Not just "anomaly detection"; explainable briefs for responders; privacy-first; built on Google stack.
15. **Team + ask** — Solo build. Looking for pilot hotel partner + mentorship.
