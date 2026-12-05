# Swiggy CampusRun — Team Aura (BNMIT)
Food for Thought 2.0 entry. Scheduled, batched delivery runs to Hostel Drop Points + AI squad cart with auto UPI split, built on Swiggy MCP.

## Structure
- `deck/` — 5-slide business case. Edit `deck.html`, then rebuild PDF + slide PNGs:
  `npm i lucide-static && pip install playwright && python build.py deck.html out.pdf`
  (`build.py` expects Chrome at /usr/bin/google-chrome; change `executable_path` if needed.)
  `model.py` holds the TAM/SAM/SOM and unit-economics assumptions.
- `prototype/` — single-file web app (`index.html`), live-mode MCP proxy (`proxy.mjs`), demo recording.
- `research/` — put survey results here.
- `features/` — feature specs outside the core CampusRun pitch (e.g. `scheduled-pickup.md`).

## Before submitting (deadline 22 Dec 2026)
- Replace every ◆ number on slide 1 with your own campus survey data.
- Team estimates (₹155/run trip, 6 drops/trip, 20% commission, ₹260 AOV, adoption rates) are labelled on the slides; defend or update them.
- Competition rule: prototype/materials must not be shared on public platforms without Swiggy approval.
