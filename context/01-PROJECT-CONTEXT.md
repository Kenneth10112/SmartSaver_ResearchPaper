# 01 — Project Context

## Identity

**Title:** SmartSaver: A Power Tracking, Management and Automated Control System for Household Use

**Researchers**
- Amboya, Kenneth E.
- Carillo, Bianca B.
- Perez, Jhude Christopher L.

**Adviser:** Herliza F. Estrada, MIT

**Institution:** Dr. Yanga’s Colleges, Inc., Technology and Engineering College for Humanity, Bocaue, Bulacan

**Degree:** Bachelor of Science in Information Technology

## Problem

Households often leave appliances running in unoccupied or unneeded spaces because control depends on memory, habit, and manual switching. The monthly bill shows the cost only after the fact and does not show which room or appliance was unnecessarily active.

## Purpose

Design, develop, and evaluate a low-cost, local-first household system that combines:

- Power/state tracking
- Manual management
- Rule-based automated control

The system should be understandable to ordinary household users, not only technical users.

## Scope

Implemented local system:

- ESP32 Hub
- ESP32-C3 wireless modules over ESP-NOW
- Wired and wireless RCWL-0516 motion sensing
- DHT11 temperature and humidity
- LM393 photoresistor light sensing
- DS3231 real-time clock
- Active buzzer
- 5 V relay modules
- Local dashboard
- One-trigger/one-action rule engine
- Manual override with bounded resumption
- Backup and restore

Not deployed or not evaluated:

- History Server reporting and analytics
- Metered energy measurement
- Mobile application
- OTA updates
- Full permanent household electrical installation
- Seamless multi-condition automation

## Research design

- Descriptive-developmental design with a quantitative evaluation component
- Iterative Waterfall development process
- 26 user participants: 6 household occupants and 20 non-household adults
- 5 IT professional evaluators, separate from the 26 users
- Technology Acceptance Model questionnaire
- ISO/IEC 25010:2023 expert evaluation
- 20 paired runtime trials
- Functional and non-functional testing

## System in plain terms

The Hub is the single controller. It stores parts, rules, devices, and preferences; reads wired sensors; exchanges ESP-NOW messages with wireless modules; evaluates rules; switches relays or sounds the buzzer; and serves a local browser dashboard.

Wireless modules are flashed with one capability each. A module does not parse dashboard commands; it reports state and receives commands through the Hub.

Pairing is human-approved: the Hub opens a window, lists candidates, the occupant assigns a unique `mod_id`, and the Hub sends the assignment. Identity persists for the session and is re-registered on later boots.

Rules have exactly one trigger and one action. Priority resolves competing rules. A manual override temporarily suppresses automation and then resumes or is cleared.

## Key limitations to preserve

- History Server is designed but not deployed.
- No metered energy reading; avoided energy is estimated from runtime and declared wattage.
- Small purposive samples.
- ESP-NOW is unencrypted in this build.
- The prototype uses low-voltage test loads, not a permanent mains installation.
- The local dashboard is single-password, not multi-user.

## Current paper status

Chapters 1–4 are drafted in `reference/current-paper.md`. The user is rebuilding the paper from the start in `paper/` to add material, reduce words, and reduce page count.

Preliminaries and appendices are already taken care of; they are out of scope for the rebuild.

The latest full copy is hosted at:

https://kenneth10112.github.io/SmartSaver-Documentation/

Treat the local reference as content evidence, not as the final structure.
