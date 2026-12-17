# Victor Reader Stream 3 TTS

Version 0.3.0, by Johnathon Wilcox.

Prototype NVDA add-on inspired by the third-generation Victor Reader Stream.
Only the device voice itself will be included, not reviewers.

## Commands

- **NVDA+Alt+F** — Sharona
- **NVDA+Alt+M** — Will
- **NVDA+Alt+E** — eSpeak NG voice
- **NVDA+Alt+0** — stop

Sharona and Will were named from Johnathon's Stream 3 unboxing video
(Sharona content voice about 22:48, Will system voice about 43:42).
Will sample added from Stream 3 volume prompts; Sharona sample still pending. This is not a full synthesizer yet.
Goal: NVDA synthesizer driver selectable with Ctrl+Insert+S, each voice
separate, device voice only even if some words are missing.

## Credits

Built with Muse from Meta (Angie), working with Johnathon Wilcox.
GitHub collaboration has been requested; GitHub Copilot had not been used
to build this add-on as of version 0.3.0.

## Python compatibility

Compatible with current Python version used by NVDA 2026 and later: Python 3.13, 64-bit. Pure Python, no native DLLs; compatible with both 64-bit NVDA 2026+ (Python 3.13) and older 32-bit NVDA, subject to API/testing.

