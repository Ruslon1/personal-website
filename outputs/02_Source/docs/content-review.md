# Content inventory and privacy review

## Sources and ownership

Owner-supplied sources: assignment PDF (`Lesson 14 - Software Engineering - TSIS 01.pdf`); `Ruslan CV.pdf`; and direct owner confirmation of Ruslan Rakhimov, Information Systems at KBTU (3rd year, 2024–2028), School No. 48 in Karaganda, Brazilian jiu-jitsu (BJJ) hobby, post-graduation ML industry & optional Master's plans, and public links.
The CV itself is a private input and is never copied into the repository or hosted directory.

| Item | Source and owner | Classification | Publication decision |
| --- | --- | --- | --- |
| Name, major, course, school | Owner's direct statement & CV | Public | Published across RU/KK/EN |
| Work history and projects | Owner's CV & public GitHub repos | Public | Summarized accurately with verified repo links |
| Technical skills and courses | Owner's CV & KBTU coursework | Public | Categorized into languages, ML and SE |
| Email, GitHub, LinkedIn, Telegram, HF | Owner's CV & public profiles | Public | Published as direct links (`mailto:` / `https://`) |
| Hobby (BJJ) and career plans | Owner's direct confirmation | Public | Included in `Beyond code` (`#life` / `#plans`) |
| Phone number (`+7 705 ...`) | Owner's CV | Omitted | Excluded from HTML, JSON and repository |
| Full CV PDF document | Owner's CV | Private | Excluded from public site and repo |
| Grades, home address, IDs | Not supplied | Omitted | Never collected or published |
| Personal photographs & project screenshots | Owner decision | Omitted | Monogram `RR` + abstract hero artwork (`hero.webp`) |
| Local variable fonts (`Inter`, `JetBrains Mono`) | SIL Open Font License 1.1 | Public / Open | Self-hosted in `assets/fonts/` (no Google CDN calls) |

## Resolved items

1. Personal hobby (Brazilian jiu-jitsu) and post-2028 career/Master's plans confirmed by the owner on 06 December 2026.
2. Owner chose a clean typographic dark editorial design with monogram `RR` and zero project screenshots.
3. Public contact links confirmed: email, GitHub, LinkedIn, Telegram and Hugging Face.

## Risks and controls

Oversharing: phone number, grades, student ID, home address and raw CV file are excluded. Automated unit test `test_T14` scans every built file for phone patterns, PDFs and secret tokens.
Copyright & licensing: no third-party game screenshots, company logos or unpermitted portraits are hosted. Self-hosted fonts (`Inter` and `JetBrains Mono`) are licensed under SIL OFL 1.1. The abstract neural-to-mountains hero graphic (`hero.webp`) was generated specifically for this site.
False claims: team games (`Ways`, `Up or Lava!`) explicitly state development-team participation; project metrics match the owner's CV and technical reports.
Generated-text bias: neutral factual tone across Russian, Kazakh and English with structural parity enforced by `tools/build.py`.
Account security: no admin login, database or server-side form exists on the website; SSH/hosting credentials remain outside the repository.
