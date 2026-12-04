---
tags: [plan]
---

# Existing Systems in Related Studies

Related to [`SmartSaver-Research-Paper.md`](SmartSaver-Research-Paper.md), section **1.2 Related Studies**.

## Answer

Yes. The Related Studies section contains entries for similar existing systems, including research prototypes, smart-plug designs, and three commercial systems.

## Research prototypes and smart plugs

| Entry | Type | What it does | Why it is a similar system |
|---|---|---|---|
| Munoz et al. (2022) | Research prototype | IoT smart meter with load control | Combines consumption measurement with control of connected loads |
| Serepas et al. (2025) | Research prototype | ESP32 smart-home gateway | Local control, energy monitoring, web dashboard, low-cost hardware |
| Mirza et al. (2026) | Research prototype | Edge-based smart-home architecture | Uses Raspberry Pi and ESP32 for affordable local automation |
| Yar et al. (2021) | Research prototype | Edge-computing smart home | Local processing, privacy, relay control, energy monitoring |
| Affum et al. (2021) | Research prototype | IoT home energy management | Monitors and controls household energy use |
| Albraheem et al. (2023) | Existing smart-plug system | Wi-Fi smart plugs and mobile app | Appliance-level energy monitoring |
| Yeboah et al. (2026) | Existing smart-plug system | ESP-12F smart plug and web platform | Appliance-level monitoring with voltage and current sensing |

## Commercial systems

| Entry | Type | What it does | Relevance and limitation |
|---|---|---|---|
| Sense | Commercial whole-home monitor | Real-time consumption and appliance-level insights through mobile and web apps | Strong analytics; primarily monitoring and insight, not general-purpose load control |
| Emporia Vue | Commercial monitor and smart-plug ecosystem | Circuit-level monitoring, smart plugs, scheduling, and load management through the Emporia platform | Close to SmartSaver’s integration goal, but tied to a vendor ecosystem |
| Home Assistant | Open-source local automation platform | Local control, integrations, dashboards, automations, and energy management | Flexible and local-first, but not a dedicated energy monitor; requires a host and configuration |

## How they are used in the paper

- **Research prototypes** establish technical feasibility and show different integration choices.
- **Smart plugs** establish appliance-level monitoring but vary in accuracy and cloud dependence.
- **Commercial systems** show that integrated monitoring and control already exist, but at the cost of vendor lock-in, analytics-only scope, or setup complexity.
- **SmartSaver** is positioned between these: low-cost, local-first, and combining monitoring, management, and rule-based automation.

## Status

- Existing-system entries verified: yes
- Research prototypes and smart plugs documented: yes
- Commercial systems added to Related Studies: yes — Sense, Emporia Vue, Home Assistant
- Commercial product citations added to the paper: yes
