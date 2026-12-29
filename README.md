<!-- readme-templates:project -->
<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/block-party-hero-dark.svg">
  <img alt="HelpDesk-Hero: A help desk game I built for Swan River Logistics (fictional 🇦🇺). Resolve tickets, manage AD users and groups, and respond to SIEM alerts. The name is built from bricks beside a blocky street concert, with a host on stage, an equaliser wall and a jumping crowd. 0 stars, 0 forks." src="./assets/block-party-hero-light.svg" width="100%">
</picture>
</p>

<p align="center"><b>HelpDesk-Hero</b> · A help desk game I built for Swan River Logistics (fictional 🇦🇺). Resolve tickets, manage AD users and groups, and respond to SIEM alerts.</p>

<p align="center"><a href="#project-overview">Project overview</a> · <a href="#features">Features</a> · <a href="#preview">Preview</a> · <a href="#installation">Installation</a> · <a href="#technologies-used">Technologies used</a> · <a href="#project-structure">Project structure</a> · <a href="#contributing">Contributing</a></p>

## Project overview

HelpDesk-Hero is a hands-on IT support simulator I built as part of my cybersecurity portfolio. I'm Baraka Fidel, a Perth-based professional with a Certificate IV in Cyber Security, and I wanted a fun way to practise and show the day-to-day skills of a help desk and junior SOC role: triaging tickets, managing users and access, and responding to security alerts under pressure.

You play a support technician at **Swan River Logistics Pty Ltd**, a fictional Perth, WA freight company. Every ticket is a small scenario that tests how you'd handle it on the job.

## Features

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/block-party-features-dark.svg">
  <img alt="The features as an album tracklist: Ticket queue, Active Directory, File shares, Mini-SIEM, Score and patience, Ranks, Two versions, 🇦🇺 Fictional setting." src="./assets/block-party-features-light.svg" width="100%">
</picture>
</p>

## Features

- 🎫 **Ticket queue:** a CRM-style queue with work notes
- 👤 **Active Directory:** mock users and groups, for resets, unlocks and group changes
- 📁 **File shares:** check and grant folder access
- 🚨 **Mini-SIEM:** a live alert feed and log to investigate
- ⭐ **Score and patience:** fast, correct fixes earn points, and mistakes cost patience
- 🏅 **Ranks:** earn a rank based on your performance
- 🐍 **Two versions:** browser (HTML) and terminal (Python)
- 🇦🇺 **Fictional setting:** Swan River Logistics Pty Ltd, Perth WA

## Preview

A game where you work through a queue of support tickets while keeping your score up and your users' patience from running out. There are two versions:

- **HTML version (`html/`):** the full browser simulator, in a single file. Just download `helpdesk-hero.html` and open it. No install needed.
- **Python version (`python/`):** the original terminal game, with 10 tickets, a score, a patience meter and ranks.

## Installation

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/block-party-install-dark.svg">
  <img alt="The install steps as an obstacle course: Clone (Get the code)." src="./assets/block-party-install-light.svg" width="100%">
</picture>
</p>

```bash
git clone https://github.com/BarakaFidel/HelpDesk-Hero.git
cd HelpDesk-Hero
```

## Technologies used

| Area | Tools |
|---|---|
| Browser version | HTML, CSS, JavaScript (single file, no dependencies) |
| Terminal version | Python 3 (standard library only) |
| Hosting | GitHub, with GitHub Pages for the live version |
| Concepts simulated | Ticketing/CRM, Active Directory users and groups, file share permissions, SIEM alerts and logs |
| Setting | Fictional company Swan River Logistics Pty Ltd, Perth WA |

## Project structure

```text
HelpDesk-Hero/
├── html/
│   ├── helpdesk-hero.html    # Browser simulator (single file)
│   └── readme.md             # How to run the HTML version
├── python/
│   ├── helpdesk.py           # Terminal version
│   └── README.md             # How to run the Python version
└── README.md                 # This file
```

## Contributing

Suggestions and improvements are welcome. This is a learning project, so ideas for new tickets are especially useful.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/block-party-encore-dark.svg">
  <img alt="The whole crowd waving goodbye. Badge unlocked: You stayed for the encore." src="./assets/block-party-encore-light.svg" width="100%">
</picture>
</p>
