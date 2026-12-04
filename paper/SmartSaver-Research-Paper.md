# ABSTRACT

Households often learn about wasted electricity only after the monthly bill arrives, when the consumption has already happened. Manual switching depends on memory, and loads can remain active in unoccupied rooms. This study developed and evaluated SmartSaver, a low-cost, local-first IoT system for household power tracking, monitoring, and automated control. The system uses an ESP32 Hub, ESP32-C3 wireless modules over ESP-NOW, a local dashboard, and a one-trigger/one-action rule engine. Implemented parts include a real-time clock, motion, climate, and light sensors, relay switching, and a buzzer.

The study used a descriptive-developmental design with an Iterative Waterfall process. Evaluation involved 26 users (6 household occupants and 20 non-household adults), five IT professional evaluators, functional testing, the Technology Acceptance Model (TAM), the ISO/IEC 25010:2023 instrument, and 20 paired runtime trials. The History Server was designed but not deployed, so server-side savings and analytics were not evaluated.

Twenty-two local functional tests passed; two server-dependent tests were not executed. TAM results indicated strong agreement overall (M = 3.26), with perceived usefulness at 3.30 and perceived ease of use at 3.13. The ISO/IEC 25010 overall mean was 3.59, rated Strongly Agree across all eight characteristics. In the runtime trials, unnecessary ON-time fell from 544.00 s manually to 3.59 s automatically, a 99.34% reduction (t = 55.27, p < .001), corresponding to an estimated 9.01 Wh per 60 W trial.

The system was acceptable, efficient, and suitable within the tested scope. It reduces reliance on memory and demonstrates local-first automation, but it is not a metered energy monitor, its wireless link is unencrypted, and the small sample limits generalization.

# LIST OF FIGURES

| Figure | Title | Page |
|---|---|---|
| 1.1 | Conceptual framework | ___ |
| 2.1 | Data gathering procedure | ___ |
| 2.2 | Iterative Waterfall Model | ___ |
| 2.3 | DFD Level 0 context diagram | ___ |
| 2.4 | Logical data-flow diagram (Level 1) | ___ |
| 2.5 | Physical architecture diagram | ___ |
| 2.6 | Hub power distribution schematic | ___ |
| 2.7 | Hub sensor and GPIO wiring schematic | ___ |
| 2.8 | Wireless relay extension-type schematic | ___ |
| 2.9 | Wireless motion schematic | ___ |
| 2.10 | Modified pull-chain relay socket | ___ |
| 2.11 | Entity relationship diagram | ___ |
| 2.12 | Home page screenshot | ___ |
| 2.13 | Parts page screenshot | ___ |
| 2.14 | Rules page screenshot | ___ |
| 2.15 | Custom-rule wizard screenshot | ___ |
| 2.16 | Config page screenshot | ___ |
| 2.17 | Login screen screenshot | ___ |
| 2.18 | Setup page screenshot | ___ |
| 2.19 | Two-semester project timeline | ___ |
| 2.20 | Verification and validation flow | ___ |
| 2.21 | Serial monitor unit-test evidence | ___ |
| 2.22 | Bench integration setup | ___ |
| 2.23 | Dashboard during system testing | ___ |
| 3.1 | Functional test summary | ___ |
| 3.2 | Non-functional test summary | ___ |
| 3.3 | Runtime comparison | ___ |
| 3.4 | TAM construct means | ___ |
| 3.5 | ISO/IEC 25010 characteristic means | ___ |

*Page numbers will be set in the Word template after pagination.*

# LIST OF TABLES

| Table | Title | Page |
|---|---|---|
| 2.1 | Distribution of all respondents | ___ |
| 2.2 | Four-point evaluation scale | ___ |
| 2.3 | Functional requirements | ___ |
| 2.4 | Non-functional requirements | ___ |
| 2.5 | Logical data entities and relationships | ___ |
| 2.6 | Hub GPIO assignments | ___ |
| 2.7 | Wireless module GPIO assignments | ___ |
| 2.8 | System data entities and relationships | ___ |
| 2.9 | Process design | ___ |
| 2.10 | Hardware development tools | ___ |
| 2.11 | Bill of materials and prototype cost | ___ |
| 2.12 | Software development tools | ___ |
| 2.13 | Third-year, second-semester schedule | ___ |
| 2.14 | Fourth-year, first-semester schedule | ___ |
| 2.15 | Team responsibilities | ___ |
| 2.16 | Unit testing areas | ___ |
| 2.17 | Test environment and participants | ___ |
| 2.18 | Requirements-to-test traceability | ___ |
| 3.1 | Functional test cases | ___ |
| 3.2 | Non-functional test checks | ___ |
| 3.3 | Runtime and timing results | ___ |
| 3.4 | Profile of user participants | ___ |
| 3.5 | Scale and verbal interpretation | ___ |
| 3.6 | Perceived usefulness — household occupants | ___ |
| 3.7 | Perceived ease of use — household occupants | ___ |
| 3.8 | Feature prioritisation — household occupants | ___ |
| 3.9 | Attitude and intention — household occupants | ___ |
| 3.10 | Perceived usefulness — non-household adults | ___ |
| 3.11 | Perceived ease of use — non-household adults | ___ |
| 3.12 | Feature prioritisation — non-household adults | ___ |
| 3.13 | Attitude and intention — non-household adults | ___ |
| 3.14 | Perceived usefulness — summary by respondent group | ___ |
| 3.15 | Perceived ease of use — summary by respondent group | ___ |
| 3.16 | TAM summary by construct and respondent group | ___ |
| 3.17 | Functional suitability | ___ |
| 3.18 | Performance efficiency | ___ |
| 3.19 | Compatibility | ___ |
| 3.20 | Interaction capability | ___ |
| 3.21 | Reliability | ___ |
| 3.22 | Security | ___ |
| 3.23 | Maintainability | ___ |
| 3.24 | Flexibility | ___ |
| 3.25 | ISO/IEC 25010:2023 summary by characteristic | ___ |
| 3.26 | Comparison matrix | ___ |
| 4.1 | User acceptance at a glance | ___ |
| 4.2 | Software quality at a glance | ___ |
| 4.3 | Runtime and indirect energy effect at a glance | ___ |

*Page numbers will be set in the Word template after pagination.*

# CHAPTER 1

## PROJECT RATIONALE

### Introduction

Electricity is a household cost that arrives after the fact. The bill explains what was spent, not what to do: it does not show which loads were left running, whether a room was occupied, or how much of the consumption was avoidable. For families on fixed or limited budgets, that turns a manageable expense into recurring uncertainty, and it was already familiar to the researchers from their own household monitoring. A household should not have to wait for the bill to learn how it uses electricity.

Globally, household energy efficiency has become central to reducing demand and managing costs. The International Energy Agency (2024) notes that efficiency gains depend not only on efficient equipment but on how energy is monitored, managed, and used. Smart-home and IoT research has produced ways to collect consumption data, connect appliances, and automate routine actions; reviews show that such systems can coordinate monitoring, scheduling, and control within a household or across a neighborhood (Etedadi Aliabadi et al., 2021), and prototype meters have combined measurement with load control (Munoz et al., 2022). These developments establish the technical feasibility of a more responsive household energy system.

In the Philippines the problem is more immediate. Electricity is a recurring household expenditure, tracked as a separate category in the Family Income and Expenditure Survey (Philippine Statistics Authority, 2024), and affordability remains a policy concern because electricity costs affect household welfare (Francisco & Basilio, 2025). A system that helps a household see and control its consumption therefore has value beyond convenience.

The problem is not only the size of the bill but the timing and visibility of consumption. Manual switching depends on memory and presence; appliances stay on in unoccupied rooms; standby loads draw power unnoticed. Conventional monitors provide readings without connecting them to actions (Munoz et al., 2022). A useful household system must close that loop: show what is happening, let the user manage it, and act when nobody is watching.

Research on residential feedback supports this direction: households can adjust behavior when consumption information is presented in a form they can understand and act on (Agarwal et al., 2023). Feedback alone does not guarantee control, however, and the literature leaves a gap between awareness and action for ordinary households that need an affordable, understandable, locally controlled solution (Etedadi Aliabadi et al., 2021; Munoz et al., 2022).

This study addresses that gap by developing **SmartSaver**, a power tracking, management, and automated control system for general household use. It combines real-time monitoring, a local dashboard, manual control of connected loads, and rule-based automation, built around a Hub and modular wireless parts that are added through capability codes rather than a redesign. In its implemented form the system supports a real-time clock, motion, climate, and light sensing, relay-controlled loads, and a local buzzer; the architecture remains extensible as new capabilities are implemented.

The study therefore designs, develops, and evaluates SmartSaver as a locally controlled household energy system that turns consumption data into practical action: it integrates tracking, management, and automation in one system, provides an interface ordinary users can understand, and determines functional suitability and user acceptance. It does not replace the electricity provider or perform billing; it addresses the household's own visibility and control over the loads connected to it.

### Related Literature

#### Household Energy Use and the Cost Problem

The literature frames household energy use as both an economic and a behavioral problem. Efficiency gains depend not only on equipment but on how energy is monitored, managed, and used (International Energy Agency, 2024), which makes household energy management a problem of information and control rather than one of replacement alone.

In the Philippines the economic dimension is especially visible. Electricity is a recurring household expenditure tracked separately in the Family Income and Expenditure Survey (Philippine Statistics Authority, 2024), and affordability remains a policy concern because electricity costs affect household welfare (Francisco & Basilio, 2025). A system that improves visibility and control therefore matters most to families whose budgets leave little room for avoidable consumption.

#### Smart Home Energy Management Architectures

Reviews describe smart-home energy management as organized around monitoring, scheduling, coordination, and control. Etedadi Aliabadi et al. (2021) systematically review coordination approaches for home energy management systems across neighborhood areas, showing that the agenda extends beyond individual appliances to how households and local systems share and respond to energy information. A household system is therefore one node in a broader problem.

Recent work shows that a local gateway can manage meaningfully without remote infrastructure. Serepas et al. (2025) designed an ESP32-based gateway supporting local control, energy monitoring, and a web dashboard on lightweight protocols, with a bill of materials costing a few dollars and memory use low enough for a microcontroller. Local-first energy management does not require expensive server hardware.

Edge computing reaches the same conclusion from another direction. Yar et al. (2021) implemented a smart-home system on a resource-constrained Raspberry Pi, keeping sensitive data in a local cloud and processing sensor data at the edge to cut bandwidth, computation, and storage costs. Their device is a single-board computer rather than a microcontroller, but the logic holds: local processing improves privacy and reduces dependence on cloud connectivity.

#### Low-Cost Hardware and the ESP32 Platform

The ESP32 is a common platform for low-cost IoT because it integrates Wi-Fi, Bluetooth, processing, and general-purpose input/output in one module. Hercog et al. (2023) present ESP32-based devices as practical vehicles for teaching and implementing IoT applications, with a toolchain and peripherals that simplify prototyping; their work supports choosing the ESP32 family, though it is an educational implementation rather than a household energy study.

Cost-focused work makes the economic argument directly. Mirza et al. (2026) propose a cost-effective edge-based smart-home architecture using a Raspberry Pi and ESP32, treating affordability and local processing as design goals, while Serepas et al. (2025) treat the ESP32 gateway as a low-cost alternative to single-board computers for always-on local control. The building blocks exist; the open question is how they are integrated.

ESP32-based metering has also been demonstrated: Pawar et al. (2025) review smart energy meters built on an ESP32 with voltage and current sensors, threshold-based load disconnection, and a web or mobile dashboard. Measurement, display, and control can share one microcontroller, the same integration logic SmartSaver applies to a household hub.

#### Wireless Communication and Sensor Constraints

A local system is only as useful as its communication link and its sensors. Levush and Luchechko (2026) evaluate ESP-NOW for low-latency indoor IoT, reporting that the protocol suits responsive local communication indoors, which supports using it between the Hub and wireless parts, where short messages and predictable response matter more than bandwidth.

Sensor choice brings different trade-offs. Hassan (2026) benchmarks several Arduino DHT11 libraries on a resource-constrained device and finds differences in flash memory use, SRAM consumption, call duration, timing variability, and reliability. Because the DHT11 is inexpensive and widely used, the finding matters: low component cost does not remove the need to validate timing, memory, and data quality, and a cheap sensor is not a transparent source of truth.

#### Feedback, Automation, and Load Control

Residential feedback research shows that consumption information can influence household behavior when it is presented in a form people understand and can act on (Agarwal et al., 2023). Feedback is necessary but insufficient: a system that only displays data leaves the household to translate it into action, while one that also supports management and automation shortens the distance between awareness and behavior.

System-level studies show what that translation looks like. Munoz et al. (2022) designed an IoT smart meter with load control, combining consumption measurement with the ability to act on connected loads, and Affum et al. (2021) present an IoT-based smart home energy management system for monitoring and controlling household use. Both integrate measurement and control, and both show the field's fragmentation, since each makes different assumptions about hardware, connectivity, and automation.

More advanced control expands the design space but raises its complexity. Latoń et al. (2024) review deep reinforcement learning for home energy management in demand response, load scheduling, and renewable integration, and identify persistent challenges in data security, scalability, and the gap between theoretical models and deployment. An ordinary household system must remain understandable, maintainable, and affordable, not merely algorithmically sophisticated.

#### Synthesis

Taken together, the literature establishes four points. Household energy management is a real economic and behavioral problem, not a technical curiosity (International Energy Agency, 2024; Philippine Statistics Authority, 2024; Francisco & Basilio, 2025). Local gateways and edge processing can monitor and control without continuous cloud dependence (Serepas et al., 2025; Yar et al., 2021). The ESP32 platform and inexpensive sensors make low-cost implementation feasible if communication and sensor limits are handled (Hercog et al., 2023; Mirza et al., 2026; Levush & Luchechko, 2026; Hassan, 2026). Feedback and automation are complementary, since information supports decisions while control turns them into action (Agarwal et al., 2023; Munoz et al., 2022; Affum et al., 2021).

What the literature does not provide is an integrated household system that treats these points as one design problem. Existing work emphasizes a single concern, whether coordination, gateway design, metering, feedback, or optimization, and assumes a particular hardware or connectivity model. The gap is not missing components, but the absence of a locally controlled, extensible system combining tracking, management, and automation in a form ordinary households can use and maintain.

### Related Studies

Most systems reviewed here are implementations rather than proposals: Munoz et al. (2022), Serepas et al. (2025), Mirza et al. (2026), Yar et al. (2021), and Affum et al. (2021) each describe an implemented monitoring or automation system, while Albraheem et al. (2023) and Yeboah et al. (2026) describe smart-plug designs. Three commercial systems, Sense, Emporia Vue, and Home Assistant, are examined to separate research prototypes from products households can buy.

#### Monitoring and Control Prototypes

Munoz et al. (2022) developed an IoT smart meter with load control, treating measurement and actuation as one system: the meter collects consumption data and the system acts on connected loads. It demonstrates the chain SmartSaver also follows of sensing, processing, display, and control, though its emphasis is on metering hardware rather than long-term household deployment.

Serepas et al. (2025) moved the same logic into an always-on local gateway that monitored consumption, executed control commands, and served a web dashboard on low memory, at a reported gateway cost of a few dollars. The deployment was an educational building, so it tests local processing rather than household behavior; its significance here is architectural, since a low-cost microcontroller can host the local management layer.

Mirza et al. (2026) combined a Raspberry Pi and ESP32 in a cost-effective edge-based smart-home architecture, treating affordability and local processing as explicit requirements rather than incidental benefits. As a proposal and prototype evaluation, it establishes low-cost edge feasibility rather than household-level savings.

Yar et al. (2021) implemented smart-home automation on a resource-constrained Raspberry Pi, using edge processing to keep sensitive data in a local cloud. They reported faster motion detection, millisecond-scale relay switching, and lower energy consumption than comparison systems. This demonstrates the value of local processing for privacy and responsiveness, but a single-board computer is costlier and more power-hungry than a microcontroller hub, leaving room for a lower-cost ESP32 implementation.

Affum et al. (2021) present an IoT-based smart home energy management system for monitoring and controlling household energy use, following the familiar architecture of sensor nodes, a central controller, and a user interface, which shows that household energy management can be built from accessible IoT components. Without a long-term household evaluation or a detailed cost comparison, its results generalize only so far.

#### Smart Plugs and Appliance-Level Data

Albraheem et al. (2023) designed an IoT smart plug system that collects active-power data through Wi-Fi smart plugs, stores it in the cloud, and presents accumulated consumption through a mobile application. Comparing plug measurements with company-labeled devices, they reported that the readings were accurate. Appliance-level monitoring is therefore practical, though the cloud-plus-application design also shows how local control can become secondary.

Yeboah et al. (2026) built a smart plug around an ESP-12F microcontroller, ZMPT101B voltage sensing, CT-406 current sensing, and an ADS1115 converter, with a locally hosted or cloud-deployable web platform for real-time monitoring. They reported measurement accuracy of 99.48% for voltage and 90.52% for current. The gap is instructive: voltage measurement was highly accurate while current remained sensitive to calibration and hardware limits, so a low-cost module should not be assumed precise by default.

#### Occupancy-Driven Automation

Wu and Yang (2026) report a 92-day A-B-A field experiment on one office floor in Shenzhen, where an IoT and edge-computing system controlled lighting and HVAC and the intelligent algorithms were disabled without informing occupants during the middle phase. They report average savings potential of approximately 25.98% for lighting and 19.50% for HVAC while the system was active, and caution explicitly that this is proof-of-concept evidence from one floor and one climate rather than a general performance estimate. The study remains valuable because it measures automation against a manual-control baseline in a real building.

#### Feedback and Behavior

Ruokamo et al. (2022) ran a randomized field experiment in Finland testing whether information nudges reduce residential electricity consumption, delivering monthly email newsletters and an online energy platform with treatments combining saving tips, platform access, and peer comparisons. Effects varied by season: registered users who received versatile feedback without social-norm comparisons reduced consumption by around 10% in wintertime, and the study notes the difficulty of engaging less-interested households. Feedback can work, but the effect depends on delivery, context, and engagement.

#### Philippine Household Energy

Palanca-Tan and Pascua (2026) examined household electricity demand in Metro Manila using localized data from 2001 to 2021. Using heat index and cooling degree days as measures of climate variability, they found that a 1°C rise in the heat index was associated with about 19 kWh more monthly household use, while an additional cooling degree day raised consumption by about 6 kWh; lower-income households were significantly less responsive, which the authors interpret as limited adaptive capacity. It is not a test of a management system, but it establishes a Philippine pattern in which demand responds to climate and income, giving a system that helps households understand those patterns a local rationale.

#### Commercial Existing Systems

Sense is a commercial whole-home energy monitor that presents real-time consumption and appliance-level insight through mobile and web applications (Sense, n.d.). It emphasizes disaggregation and energy intelligence: the household learns what is consuming power, but the product monitors rather than controls arbitrary loads, representing the high end of consumer visibility where the value lies in analytics.

Emporia Vue takes a circuit-level approach, measuring consumption at individual circuits, while the wider Emporia platform combines the monitor with smart plugs, scheduling, and load management (Emporia Energy, n.d.). This is closer to SmartSaver's integration goal because monitoring and control sit in one ecosystem; the trade-off is ecosystem dependence, since the depth of control depends on which compatible devices are installed.

Home Assistant is an open-source home automation platform that prioritizes local control and privacy, with a large integration library and dashboards, automations, and energy-management features (Open Home Foundation, n.d.). It is not a dedicated energy monitor and ships with no sensing hardware: it is a general hub that becomes an energy system only after meters, plugs, or sensors are integrated. Its strength is flexibility; its cost is configuration and maintenance effort, which can bar ordinary households.

These systems clarify the gap. Sense offers analytics but limited direct load control; Emporia offers an integrated ecosystem within a vendor platform; Home Assistant offers local flexibility but requires technical setup and separate hardware. SmartSaver sits between them: a low-cost, local-first system combining monitoring, management, and rule-based automation on hardware the researchers can assemble and explain.

#### Synthesis

The studies cover three kinds of evidence. Prototype studies show that low-cost hardware can measure consumption, control loads, and host a local interface (Munoz et al., 2022; Serepas et al., 2025; Mirza et al., 2026). Smart-plug studies show that appliance-level data are feasible but that accuracy and cloud dependence vary (Albraheem et al., 2023; Yeboah et al., 2026). Field studies show that automation and feedback can produce measurable savings or behavior change, though the effects are context-dependent and often limited to specific populations or buildings (Wu & Yang, 2026; Ruokamo et al., 2022).

The Philippine study adds the local dimension the international prototypes lack, since demand is sensitive to climate and income and lower-income households may adapt less easily (Palanca-Tan & Pascua, 2026). The commercial systems add a caution: integrated monitoring and control already exist, but are analytics-focused (Sense, n.d.), tied to a vendor ecosystem (Emporia Energy, n.d.), or dependent on a general-purpose hub that requires configuration (Open Home Foundation, n.d.). Few reviewed systems combine local monitoring, manual management, and rule-based automation in one extensible household system, and fewer still evaluate that combination with ordinary users. That is the empirical space this study fills.

### Statement of the Problem

Households continue to face persistent energy waste for lack of an integrated, non-invasive system capable of tracking, monitoring, and controlling power consumption at the room level. Current practice relies on occupants remembering to switch appliances off, so devices remain active in unoccupied spaces with no mechanism to detect or resolve the waste. Existing control solutions are either too invasive for a typical home or too limited in scope to constitute a complete management system.

#### General Problem

How can an IoT-based power tracking, monitoring, and control system be designed, developed, and evaluated to improve the overall efficiency of a home's power usage?

#### Specific Problems

1. How can an IoT-based power tracking, monitoring, and control system be developed to improve a home's power usage efficiency through wireless, room-level detection of active appliances in unoccupied spaces and automated control of those appliances through user-defined rules, without permanent modification to the home's electrical installation?
2. How can the system be designed and implemented so that household occupants can configure and operate it safely, and so that control of the home's appliances is protected from unauthorized access?
3. How can the system provide efficient and user-friendly processes for power tracking, management, and control, including rule configuration, device pairing and identification, manual override of automation, live device-state monitoring, and local management processes?
4. What is the level of user acceptance of the developed system in terms of Perceived Ease of Use (PEOU) and Perceived Usefulness (PU)?
5. Is there a significant relationship between Perceived Ease of Use (PEOU) and Perceived Usefulness (PU) in influencing users' acceptance of the system?
6. How does the system perform based on the ISO/IEC 25010:2023 software quality model in terms of Functional Suitability, Performance Efficiency, Compatibility, Interaction Capability, Reliability, Security, Maintainability, and Flexibility?
7. Based on the evaluation results, is the developed power tracking, monitoring, and control system acceptable, efficient, and suitable for installation in a household?

### Objectives of the Study

#### General Objective

This study aims to design, develop, and evaluate an IoT-based power tracking, monitoring, and control system that improves the overall efficiency of a home's power usage.

#### Specific Objectives

1. To develop an IoT-based power tracking, monitoring, and control system that improves a home's power usage efficiency through a wireless hub-and-module architecture that discovers candidate modules, supports human-approved pairing, supervises modular sensing and switching nodes, evaluates user-defined rules against live sensor and schedule data, and executes appliance control without permanent modification of the home's electrical installation.
2. To design and implement safeguards that protect configuration and control of the home's appliances through a password-protected interface and an authenticated link between the hub and its history server.
3. To develop an efficient and user-friendly system supporting the key management processes of automated rule configuration, per-device pairing and identification, manual override of automation, live device-state monitoring, and local management.
4. To determine the level of user acceptance of the developed system in terms of Perceived Ease of Use (PEOU) and Perceived Usefulness (PU).
5. To determine if there is a significant relationship between Perceived Ease of Use (PEOU) and Perceived Usefulness (PU) in influencing users' acceptance of the system.
6. To evaluate the system based on the ISO/IEC 25010:2023 software quality model in terms of Functional Suitability, Performance Efficiency, Compatibility, Interaction Capability, Reliability, Security, Maintainability, and Flexibility.
7. To determine the overall acceptability, efficiency, and suitability of the developed power tracking, monitoring, and control system based on the evaluation results.

### Scope and Delimitation

#### Scope

This study covers the design, development, and evaluation of **SmartSaver**, an IoT-based power tracking, monitoring, and control system for general household use, defined by the following modules. The History Server is part of the design but is not deployed in this version; its reports, analytics, and savings estimates are planned capabilities, not evaluated outputs.

**User Management Module.** The system follows a single-user ownership model. The occupant sets the dashboard credentials during setup and is the only user of the Hub dashboard; no multiple roles, separate accounts, or per-user permissions are implemented.

**Authentication Module.** The module verifies the credentials entered during setup, issues the short-lived session token used by the dashboard's HTTP API and WebSocket, and authenticates the Hub to the History Server through a shared API key. These controls protect the household's own interface and server link, not a multi-user organizational environment.

**IoT Home Tracking Module.** This module is the sensing foundation: it monitors room-level occupancy through a wired motion sensor and paired wireless motion modules built around the RCWL-0516 microwave sensor, reads temperature, humidity, and ambient light through wired sensors attached to the Hub, and receives state reports from remote Wireless Modules that switch connected loads.

**IoT Home Monitoring Module.** This module builds on the tracking layer by continuously collecting and evaluating sensor readings and actuator state reports from the Hub's wired parts and from paired Wireless Modules over ESP-NOW. Readings, appliance transitions, and topology changes are forwarded to the History Server when one is available; the server is not deployed, so forwarding and durable storage are designed rather than evaluated operations.

**Automated Control Module.** This module executes appliance control when a user-defined rule's trigger condition is met. Triggers may be based on time, a wired or wireless sensor threshold, or an appliance's reported state; actions may switch a relay, sound the buzzer, or command a remote module. Overlapping rules are resolved by a defined priority order so that one command is issued per target, and an automated action can be overridden manually for a bounded period.

**Reporting Module (designed, not deployed).** The module is designed to present estimated savings in hours, kilowatt-hours, and currency, with a per-appliance breakdown and a payback-progress figure derived from the owner's declared hardware and hosting cost. Savings reporting is therefore planned rather than operational.

**Analytics Module (designed, not deployed).** The module is designed to visualize historical energy use and system health: summary and per-appliance savings for selectable periods, daily savings trends, sensor readings over time, and reliability indicators for Hub uptime, sensor staleness, and wireless module presence. A separate advisory panel is planned to surface potential savings from sensor context without mixing that estimate into reported actual savings. The current study evaluates the local dashboard and control functions, not the server-side analytics.

#### Delimitation

The study excludes advanced functionalities such as AI-based predictive analytics or automated decision-making beyond rule-based logic. It is limited to the core functions identified in the scope: room-level occupancy and environmental sensing, appliance state monitoring, rule-based automated control, manual override, and local configuration management. Energy savings would be computed from appliance operating hours and user-declared baselines rather than measured electrical consumption; the system does not perform true power metering, does not claim revenue-grade accuracy, and does not treat savings as an evaluated output.

The system does not support integration with external platforms such as utility provider APIs, smart-meter systems, or third-party home-automation platforms. It operates as a standalone system for the internal use of a single household.

Development, testing, and evaluation involve the household occupants as respondents, together with individuals outside the household for the usability portion. Results are limited to the rooms and appliances covered by the test deployment.

The study involves IoT hardware components including ESP32 and ESP32-C3 microcontrollers, a digital real-time clock, a wired microwave motion sensor, wireless RCWL-0516 motion modules paired over ESP-NOW, a temperature and humidity sensor, an LM393 photoresistor module, an active buzzer, and relay modules; it excludes custom-manufactured hardware and specialized industrial-grade electrical devices, since all components are commercially available off-the-shelf modules. Electrical work is limited to low-voltage direct-current breadboard and prototype assemblies: the only mains connection is the enclosed 12 V, 5 A supply plugged into a wall outlet, and the system does not perform permanent mains wiring, does not measure mains current, and claims no calibrated electrical measurement in this version.

The system implements basic to intermediate security mechanisms: a password-protected dashboard session for the Hub's own interface and a shared-secret API key that authenticates the Hub to the History Server. Wireless module traffic is currently unencrypted because the current ESP-NOW build relies on broadcast discovery frames and does not implement link encryption; the pre-shared and local master keys remain defined but disabled, and this is recorded as a limitation. Advanced security such as multi-factor authentication, biometric verification, per-user accounts on the History Server, and transport-layer encryption is not included. Hub-to-server traffic is plain HTTP, so deployment guidance restricts the shared key to a trusted network and records transport encryption as a planned enhancement.

### Significance of the Study

This study contributes to a practical household problem: the gap between knowing that electricity is wasted and being able to identify and stop that waste. Its significance is discussed in terms of the groups most directly affected.

**Household occupants.** The primary beneficiaries are the occupants of the household that uses SmartSaver. The system gives them a local view of which parts are active, lets them switch loads manually, and applies rules when a room is empty or a condition is met, reducing reliance on memory without permanent electrical work. The runtime reduction reported in this study, while estimated rather than metered, indicates that the system can remove unnecessary operation that a household would otherwise pay for.

**The researchers.** The project gave the researchers direct experience in embedded firmware, ESP-NOW communication, local web development, rule-engine design, hardware assembly, and structured evaluation, and required them to document, test, and defend design choices rather than only build a prototype. Those skills are transferable to future software and hardware work.

**Future researchers and IT students.** The study documents a baseline for a low-cost, local-first IoT system: the architecture, capability model, one-trigger/one-action rule engine, pairing workflow, and evaluation instruments are all described, and the limitations are recorded rather than hidden. Future researchers can reuse the design, extend the capability set, or evaluate the architecture in a different domain.

**The technical adviser and faculty.** The completed prototype and paper serve as a teaching reference for embedded systems, IoT, human-computer interaction, and capstone research, showing how a hardware and software system can be scoped, tested, and evaluated within an academic timeline, including the compromises of a small sample and an undeployed reporting server.

**The IT community.** The design is a reference for low-cost, local-first automation: commodity microcontrollers, a local dashboard, an inspectable rule engine, and an extensible capability model. It does not claim to replace commercial energy monitors or a deployed analytics service, but it shows what can be built without a cloud dependency at household scale.

### Theoretical Framework

This study is anchored on **Bounded Rationality** for the household problem and the **Technology Acceptance Model** for user acceptance, with **Cognitive Load Theory** as a supporting lens explaining why the interface and automation must reduce mental effort rather than add to it.

#### Bounded Rationality

Bounded rationality starts from the observation that people do not make fully rational decisions in the economic sense. Simon (1955) argued that human decision-making is constrained by limited information, attention, and computational capacity, so people satisfice: they choose an option good enough for the situation rather than searching for the optimal one. In a household this appears as habit and routine, since occupants do not continuously compare the cost of every appliance against its benefit but rely on memory, convenience, and available information.

This is the condition SmartSaver addresses. The household receives a bill after consumption has occurred, and the occupant cannot attend to every load in every room; remembering to switch off a light is a small decision repeated many times, and bounded rationality predicts some will be missed. The result is not carelessness but the normal consequence of limited attention, which automation and room-level sensing can offset with an external rule that does not depend on remembering in the moment.

Recent energy research applies the premise to demand response. Marín Radoszynski and Pinson (2021) model heterogeneous agents as bounded-rational rather than perfectly rational and show that the assumption changes the dynamics of coordinated electricity demand, supporting the position that household energy behavior cannot be modelled as simple optimization. The design implication is that SmartSaver should reduce the number of decisions the household must make, not simply present more data.

#### Cognitive Load Theory as a Supporting Lens

Cognitive Load Theory explains why added information can become a burden. Sweller (1988) proposed that working memory is limited and that problem-solving imposes a load interfering with learning and performance; in an interface, extraneous load comes from unnecessary controls, unclear labels, dense layouts, and the need to remember where information is located. When that load is high, users do not decide better; they disengage or make mistakes.

Smart home research shows the risk in practice. Zhou et al. (2023) found that complex smart-home interfaces increased cognitive load, especially for older users, and proposed clearer visual hierarchy, combined icons and text, reduced density, and explicit device-state indicators. This is consistent with SmartSaver's dashboard, where the household should see what is on, what is off, and which rule is active without reconstructing that from memory.

Cognitive load is a supporting mechanism rather than a separate theory: automation removes the load of remembering, and the dashboard must keep the load of operating and checking low.

#### Technology Acceptance Model

The Technology Acceptance Model explains why users adopt or reject a system. Davis (1989) identified two central beliefs, perceived usefulness (PU), the degree to which a person believes the system improves performance, and perceived ease of use (PEOU), the degree to which the person believes it is free of effort. These beliefs shape attitude and intention to use and have been applied widely to household technologies.

Smart-home research supports the model's relevance. Ferreira et al. (2023) examined consumers' intention to use and recommend smart-home technologies and found acceptance shaped by perceived value and user context, including environmental awareness. A technically functional system is not automatically accepted; the household must see it as useful and usable.

TAM is directly connected to the evaluation. Specific Problems 4 and 5 ask for the level of acceptance in terms of PEOU and PU and for the relationship between the two constructs, and the framework guides their descriptive analysis.

#### Integration of the Framework

The three theories describe one chain. Bounded rationality explains why the problem exists, since attention is limited and manual control depends on memory. Cognitive load explains why a complicated interface would reproduce that problem inside the system, and TAM explains why the system must be both useful and easy to use to be accepted at all.

The framework therefore yields three design expectations:

1. Automation should remove routine decisions from the occupant rather than require more monitoring.
2. The interface should expose state, rules, and overrides with low extraneous load.
3. Acceptance should depend on perceived usefulness and perceived ease of use, with the two beliefs related to each other.

The study does not measure cognitive load as a separate variable or test bounded rationality directly. Those theories frame the problem and the design; TAM supplies the measured acceptance constructs, while ISO/IEC 25010:2023 supplies the quality evaluation. This keeps the framework explanatory without overclaiming what the instruments test.

### Conceptual Framework

This study uses an **Input-Process-Output-Feedback (IPO-F)** framework. The model treats SmartSaver as a household system that converts sensed conditions and user-defined rules into control actions, then uses the resulting state and history to inform the next cycle of decisions.

#### Input

The inputs are the conditions and instructions the system needs before it can act: room-level occupancy from the wired and wireless motion sensors, temperature and humidity from the climate sensor, ambient light from the photoresistor, the real-time clock, and the reported state of connected appliances. The household also supplies automation rules, device names, power ratings, baseline behavior, tariff rate, and manual commands through the dashboard.

These inputs are not neutral data. They represent the household's intent: which appliance should respond, under what condition, and for how long. Output quality therefore depends on both sensor accuracy and the clarity of the user's configuration.

#### Process

The process layer performs four connected functions. It **tracks** sensor readings and actuator states, including the last-seen time of each wireless module. It **monitors** those readings against the rules and expected device behavior. It **decides** which rule applies, resolving overlaps by the defined priority order so that one command is issued per target. It **acts** by switching a relay, sounding the buzzer, or sending a command to a wireless module. Each action and state transition is logged for reporting.

The process is deliberately rule-based. It does not infer intent or predict consumption; it evaluates explicit conditions against live data. This keeps behavior inspectable, since the household can see why an appliance switched and the researchers can test the same condition repeatedly.

#### Output

The outputs are the observable results of the process: appliance control actions, live device states on the dashboard, and local device and rule status. Savings reports and the advisory "could have saved" estimate are designed outputs that depend on the History Server; because the server is not deployed, they are planned outputs rather than observed results. At the evaluation level, the outputs also include the measured PEOU and PU scores and the ISO/IEC 25010:2023 quality ratings.

The framework distinguishes two kinds of output. **Operational output** is what the system does in the home: switches and states. **Evaluation output** is what the study measures: acceptance, quality, and suitability. Keeping them separate prevents a working prototype from being treated as automatically acceptable, and prevents planned savings reporting from being presented as an observed result.

#### Feedback

Feedback closes the loop. When the History Server is deployed, historical reports will show the household which appliances account for the most runtime and where the estimated savings come from, so that rules, baselines, or device assignments can be adjusted. Manual overrides give immediate feedback to the system, and the resulting state is recorded for later review. Sensor readings also feed back into rule evaluation, so the system responds to occupancy and ambient changes rather than to a fixed schedule alone.

The loop carries the routine decisions the bounded household would otherwise miss and must present results without adding effort to operate or check the system.

#### Variables and Relationships

The **independent variables** are the implemented system and its interface: the tracking, monitoring, and control functions, the rule configuration, and the dashboard design. The **dependent variables** are operational efficiency, observed through unnecessary runtime and control behavior; user acceptance, measured through PEOU and PU; and software quality, measured through the ISO/IEC 25010:2023 characteristics. Savings reporting is not a dependent variable because the History Server is not deployed.

Household context acts as a **moderating condition** rather than a controlled variable. Occupancy patterns, appliance mix, room layout, and user experience can change how much unnecessary runtime the system avoids and how easily it is used; the study does not manipulate these conditions but evaluates the system within the actual test deployment and reports results in context.

![Figure 1.1: Conceptual framework of SmartSaver using the Input-Process-Output-Feedback model](figures/figure-1.1-conceptual-framework.png)

*Figure 1.1. Conceptual framework of SmartSaver using the Input-Process-Output-Feedback model.*

### Hypothesis of the Study

The study tests whether SmartSaver reduces unnecessary appliance runtime, thereby indirectly reducing energy waste. The primary outcome is runtime, not metered electricity consumption.

**Null Hypothesis (H0).** SmartSaver does not significantly reduce unnecessary appliance runtime compared with the existing manual monitoring approach.

**Alternative Hypothesis (H1).** SmartSaver significantly reduces unnecessary appliance runtime by automating appliance control according to user-defined rules evaluated against live sensor data, time of day, and the reported state of the appliances, thereby indirectly reducing energy waste.

For this study, **unnecessary runtime** is operationalized as actuator ON-time under unoccupied or unneeded conditions. The comparison condition is the household's manual monitoring practice. **Indirect energy saving** is estimated from the avoided runtime and the appliance's declared wattage; it is not a metered kilowatt-hour measurement.

A secondary operational indicator is **response time**, the interval between a satisfied trigger and the resulting actuator command or state confirmation. The hypothesis was evaluated using logged runtime and timing evidence. Because the study does not install a separate manual-control group, the comparison is operational rather than a controlled experiment, and the results are interpreted with that limitation.

### Definition of Terms

#### Conceptual Definitions

**Actuator.** A device that converts a control signal into physical action, such as switching a load (Hercog et al., 2023).

**Automation rule.** A condition-action statement that tells a system what to do when a condition is true.

**Capability.** A description of what a part can sense or do, independent of the physical module providing it.

**Dashboard.** A browser-based interface presenting system state and control functions in one place.

**Energy waste.** Energy consumed without delivering a useful service, such as a load running in an unoccupied room.

**ESP-NOW.** A connectionless, peer-to-peer Wi-Fi protocol from Espressif for low-overhead device messaging (Espressif Systems, n.d.).

**History Server.** An optional reporting service that receives system events and computes historical summaries and estimated savings.

**Hub.** The central controller in a hub-and-module system that coordinates devices, stores configuration, and serves the interface.

**Indirect energy saving.** An estimate of avoided energy from avoided operating time and a declared power rating, not a metered measurement.

**Local-first.** A design approach keeping core data and control on the local device or network, with remote services optional (Serepas et al., 2025).

**Manual override.** A user command that temporarily replaces automation output for a selected actuator.

**Pairing.** The process of adding a wireless module to the Hub and assigning it a unique identity.

**Perceived Ease of Use (PEOU).** The degree to which a person believes that using a system will be free of effort (Davis, 1989).

**Perceived Usefulness (PU).** The degree to which a person believes that using a system will improve performance or help accomplish a task (Davis, 1989).

**Sensor.** A device that detects a physical condition and converts it into a signal a controller can read (Hercog et al., 2023).

**Unnecessary runtime.** Actuator ON-time that occurs when the load is not needed, such as after a room is vacated.

**Wireless module.** A remote node providing one sensing or switching capability that communicates with the Hub without a data cable.

#### Operational Definitions

**Actuator.** In SmartSaver, a relay channel or the local buzzer; a wireless actuator reports its resulting state back to the Hub.

**Automation rule.** In this study, one trigger and one action, with overlapping rules resolved by a fixed priority order; a rule can be enabled or disabled.

**Capability.** The coded part type that maps a device to its sensing or switching behavior; catalog-only parts are visible but not working hardware until implemented.

**Dashboard.** Four main pages (Home, Parts, Rules, and Config) plus login and setup states, served by the Hub and used on a phone or desktop browser.

**Energy waste.** Not measured directly; represented by unnecessary actuator runtime and reported through the indirect estimate below.

**ESP-NOW.** Used for Hub-to-module messages, with a channel-hop discovery sequence and occupant-approved pairing; the current build does not encrypt the link.

**History Server.** Part of the design but not deployed in this version; outside the evaluated local control path, with savings and payback outputs planned rather than observed.

**Hub.** The ESP32 controller that owns the parts registry, rules, paired-device records, session state, and local dashboard.

**Indirect energy saving.** In this study, the estimate is:

```text
Estimated energy saved (kWh) = avoided ON-time (hours) × declared wattage (W) / 1000
```

It is not a metered kilowatt-hour reading and is not used as a utility-bill calculation.

**Local-first.** The Hub continues to monitor, evaluate rules, and control loads without the History Server, which remains an optional reporting layer.

**Manual override.** Suppresses automation for one actuator for a bounded period; clearing it returns the actuator to rule control.

**Pairing.** Opening the Hub's pairing window, selecting a candidate module, and assigning a unique lowercase `mod_id`.

**Perceived Ease of Use (PEOU).** Measured by the eight ease-of-use items in Part II of the TAM questionnaire on a four-point agreement scale.

**Perceived Usefulness (PU).** Measured by the eight usefulness items in Part II of the TAM questionnaire on a four-point agreement scale.

**Sensor.** In the implemented build, the real-time clock, the wired and wireless RCWL-0516 motion sensors, the DHT11 climate sensor, and the LM393 light module.

**Unnecessary runtime.** The interval between room vacancy and actuator switch-off: the manual condition times until the occupant remembered, the automatic condition the relay-off event.

**Wireless module.** An ESP32-C3 board flashed with one capability, motion or relay, and paired to the Hub over ESP-NOW.

# CHAPTER 2

## SYSTEM DEVELOPMENT AND METHODOLOGY

### Research Design

This study used a **descriptive-developmental research design with a quantitative evaluation component**. The developmental component produced the SmartSaver prototype, the descriptive component documented its behavior and the users' assessment of it, and the quantitative component tested the runtime hypothesis and summarized the TAM acceptance data and ISO/IEC 25010:2023 expert ratings. The History Server is designed but not deployed; throughout this paper, every server-dependent statement describes designed capability rather than observed production behavior.

#### Developmental Component

The developmental component followed a structured cycle of requirements analysis, design, implementation, testing, and evaluation. Requirements came from the household problem and the statement of the problem; the design translated them into the Hub, the wireless modules, the rule engine, and the dashboard; implementation produced the working prototype; and testing and evaluation checked whether it behaved as intended. The component is developmental rather than experimental because the researchers built the artifact under study: the goal was a working system judged against its specified functions and quality criteria, not a comparison of two treatments.

#### Descriptive Component

The descriptive component documented what the system does and how users responded to it: the implemented functions, the supported parts, the pairing and rule workflows, device states, the conditions of testing, the participant profile, and the settings in which the system was used. Describing those conditions matters because the study is a capstone project rather than a laboratory experiment; it prevents the results from being read as if they came from a controlled comparison.

#### Quantitative Component

The quantitative component used the Technology Acceptance Questionnaire, the local runtime comparison, and the ISO/IEC 25010:2023 expert form. TAM data were summarized as mean PEOU and PU scores and examined for their descriptive association; they were not used for the primary hypothesis. ISO data were summarized by characteristic and overall rating across the five IT professionals. The design is cross-sectional: each participant or evaluator completed the instrument once, after using or inspecting the system, so the results describe the system at the point of evaluation rather than changes over time.

#### Why the Design Fits

The design meets three demands: building and testing the prototype (developmental), documenting the implemented system and its context (descriptive), and measuring acceptance and quality with structured instruments (quantitative). It also supports triangulation, since user acceptance, expert quality ratings, and functional testing are different forms of evidence whose agreement or disagreement is more informative than any one alone: a high acceptance score cannot compensate for a failed function, and a strong functional test cannot establish usability.

### Research Subjects

The user evaluation involved **26 participants** in two groups. **Six household occupants** from the researchers' residential neighborhood in Bocaue, Bulacan were the actual occupants of the homes where the prototype was tested, so they knew the rooms, appliances, and routines the system was intended to support, which allowed evaluation in a natural household setting. **20 non-household adults** recruited from outside the household evaluated the same prototype through demonstration and guided use; they had no prior familiarity with the researchers' homes but could still assess the dashboard, the pairing and control flow, and the clarity of feedback.

The household group was selected through **purposive sampling** because participants had to be actual occupants of the test homes, and the non-household group through **convenience sampling** from adults available at the testing location during the scheduled period. Both are appropriate when the study needs participants who meet a specific role or are accessible within the testing window (Etikan et al., 2016).

Inclusion criteria were: at least 18 years old; able to read and follow simple on-screen instructions; basic experience using a web browser or smartphone; and not a member of the research team. Household participants additionally had to reside in or regularly occupy one of the test homes, and non-household participants had to be adults outside it. Individuals below 18, unable to use a browser with minimal assistance, or already familiar with the expected results were excluded.

Both groups completed the Technology Acceptance Questionnaire after using the system: household participants in the context of their own rooms and appliances, non-household participants after the demonstration and guided tasks.

In addition, **five IT professionals working in the industry** served as expert evaluators for ISO/IEC 25010:2023, selected through purposive sampling for experience in software development, embedded systems, IoT, or systems evaluation. They were not counted among the 26 user participants and evaluated the system separately through inspection, demonstration, and documentation.

**Table 2.1. Distribution of All Respondents**

| Respondent group | Role in the study | Number | Share |
|---|---|---:|---:|
| Household occupants | Actual occupants of the test homes; completed the TAM and usability tasks | 6 | 19.4% |
| Non-household adults | Adults outside the test household; completed the TAM and usability tasks | 20 | 64.5% |
| **User participants** | **Household and non-household users combined** | **26** | **83.9%** |
| IT professionals | Expert evaluators for the ISO/IEC 25010:2023 instrument | 5 | 16.1% |
| **Total respondents** | **All participants in the study** | **31** | **100.0%** |

The 26 user participants and the five IT professionals are separate panels: the experts did not complete the TAM, and the users did not complete the ISO/IEC 25010 form.

Household testing took place in the researchers' residential neighborhood because it provided a realistic setting for room-level sensing, appliance control, and daily routines; non-household testing took place in a neutral community setting because it gathered adults who could evaluate the interface and control flow within one session. The home setting tested everyday use; the community setting tested whether new users could understand and operate the system.

The sample of 26 is adequate for descriptive analysis but is not a large probability sample, and the five experts provide a professional quality assessment rather than an additional user sample. Results are therefore interpreted as evidence from the study's test deployment, not as estimates for Filipino households generally.

### Research Instruments

The study used two instruments: a Technology Acceptance Questionnaire and a full ISO/IEC 25010:2023 expert evaluation instrument. The 15-step SmartSaver user guide structured the hands-on session but was a testing procedure, not a scored instrument. Questionnaire items are provided in the appendices.

**Table 2.2. Four-Point Evaluation Scale**

| Numerical value | Verbal interpretation | General meaning |
|---:|---|---|
| 4 | Strongly Agree | The statement is fully true for the system. |
| 3 | Agree | The statement is true for the system. |
| 2 | Disagree | The statement is not true for the system. |
| 1 | Strongly Disagree | The statement is strongly untrue for the system. |

The same four-point scale is used for both instruments, with no neutral midpoint; Table 3.5 repeats the scale with mean ranges.

#### Technology Acceptance Questionnaire

The Technology Acceptance Questionnaire was adapted from the Technology Acceptance Model (Davis, 1989) and contextualized to SmartSaver's dashboard, automation rules, and device-control tasks. It used a **four-point Likert scale**, from 1 (Strongly Disagree) to 4 (Strongly Agree). Part I contained seven feature-prioritization items asking how important each function was for managing household electricity; Part II contained seven Perceived Usefulness and eight Perceived Ease of Use items; Part III contained four attitude-toward-use and intention-to-use items, summarized descriptively and not used as a hypothesis. Three savings-related items describe a planned capability rather than a deployed History Server, so responses to them are interpreted as expectations about the planned reporting function, not evidence of observed savings.

#### ISO/IEC 25010:2023 Evaluation Instrument

The quality instrument was the **full 36-statement expert form plus one overall rating**, based on the eight product-quality characteristics of ISO/IEC 25010:2023: functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, and flexibility (International Organization for Standardization, 2023). It used the same four-point scale with no neutral midpoint.

The 2023 terminology replaces the older "usability" and "portability" top-level labels with **interaction capability** and **flexibility**: interaction capability covers learnability, operability, user error protection, interface aesthetics, and accessibility, while flexibility covers adaptability, scalability, installability, and replaceability. **Safety** is part of the 2023 model but is excluded from this study's scope.

The instrument was administered to the five IT professionals, not the 26 users. Evaluators recorded their position, area of expertise, years of experience, and the nature of their evaluation, such as source-code review, hardware inspection, dashboard operation, demonstration observation, or documentation review. Because the server is not deployed, statements about savings computation, health indicators, and server-dependent reporting were judged from the documented design and the demonstration rather than from a live server.

#### Administration

The TAM questionnaire was administered after each user used the system: household participants in their own homes, non-household participants after the guided session. The ISO/IEC 25010 form was administered separately to the IT professionals after inspection and demonstration. The 15-step guide kept hands-on sessions consistent, covering signing in, reading the dashboard, pairing modules, toggling parts, testing overrides, creating rules, and reviewing configuration. No separate usability checklist was scored, because the TAM PEOU items and the ISO interaction capability statements already capture perceived ease of use and interface usability.

#### Validation and Reliability

The instruments were reviewed by the adviser for content alignment with the statement of the problem and the objectives and revised for clarity before administration. The TAM items were checked against the PEOU and PU definitions, and the 36 ISO statements against the eight characteristics. Internal consistency was assessed with Cronbach's alpha for the TAM responses, reported in Chapter 3; expert ratings were summarized descriptively because the five evaluators formed a purposive professional panel rather than a probability sample.

### Data Gathering Procedure

Data gathering proceeded in four stages: preparation and consent, household testing, non-household adult testing, and expert evaluation, kept separate so that user responses, expert ratings, and functional observations could be analyzed without mixing their sources.

#### Preparation and Consent

Before each session the researchers explained the purpose of the study, the system's functions, and the limits of the current build. Participants were told that responses would be used only for academic research, reported in aggregate, kept confidential, and that participation was voluntary with withdrawal possible at any time without penalty. Consent was obtained before testing began; 2.6 states the consent and confidentiality terms in full.

#### Household Testing

The six household participants were oriented in their homes. The researchers explained the Hub, the paired wireless modules, the wired sensors, and the dashboard, then let participants use the system themselves following the 15-step guide: signing in, reading the dashboard, identifying paired modules, switching a load manually, creating a simple rule, applying an override, and checking the configuration pages. Participants worked at their own pace; the researchers observed where assistance was needed and answered questions but did not complete tasks for them. Each participant then completed the questionnaire. The household setting allowed the system to be evaluated against the rooms, appliances, and routines it was intended to support.

#### Non-Household Adult Testing

The 20 non-household adults were gathered in a neutral community setting for a single guided session. The researchers introduced the system, demonstrated the dashboard and a paired module, and let participants perform the same representative tasks under the same 15-step guide. Participants then completed the questionnaire. The purpose was to test whether first-time users could understand the dashboard, the pairing flow, manual control, and rule creation; the community setting was not used for the ISO instrument.

#### Expert Evaluation

The five IT professionals evaluated the system separately, inspecting its documentation, observing a demonstration or operating the dashboard, and reviewing implementation evidence for the quality characteristics before completing the full 36-statement form plus the overall rating. Server-dependent statements were judged from the documented design and the demonstration rather than from a live server.

#### Data Handling

After each session the researchers checked instruments for completeness, assigned a non-identifying code to each respondent or evaluator, and separated user TAM responses from expert ISO responses. Missing responses were excluded only from the affected computation and never replaced with invented values. Encoded data were stored in a secured workspace accessible only to the researchers, and results were summarized in aggregate.

![Figure 2.1: Data gathering procedure](figures/figure-2.1-data-gathering-procedure.png)

*Figure 2.1. Data gathering procedure.*

### Data Analysis and Statistical Treatment

The analysis combined descriptive statistics, reliability testing, hypothesis testing, and descriptive interpretation of the expert ratings. User and expert data were analyzed separately because they came from different groups and instruments.

#### Descriptive Analysis

TAM responses were summarized with means and standard deviations for Perceived Usefulness, Perceived Ease of Use, and the four attitude/intention items forming the acceptance score, and the same treatment was applied to the seven feature-prioritization items describing which functions participants valued most. Because the scale has no neutral midpoint, means were interpreted using the scale in Table 3.5. ISO/IEC 25010:2023 ratings were summarized by characteristic and as an overall mean across the five evaluators and interpreted on the same scale.

#### Reliability

Cronbach's alpha was computed for the TAM scales, interpreted against the conventional .70 threshold for acceptable consistency, with the coefficients reported in Chapter 3. The expert ratings were not treated as a scale because the five evaluators formed a purposive professional panel.

#### Hypothesis Testing

The primary hypothesis was evaluated by comparing **unnecessary actuator ON-time** under two conditions: manual monitoring and SmartSaver's rule-based control. In the manual condition the test load was left on after the room was vacated, as in normal household practice; in the automated condition the motion-clear rule switched it off. The same room, load, and rule were used across trials so the comparison was not confounded by a different appliance or placement.

Because the server is not deployed, runtime and timing data were captured from the local event log or serial timestamps, and the analysis used minutes or seconds of unnecessary ON-time per trial rather than a server-computed figure. The difference was tested with a paired-samples t-test when paired differences were approximately normal, or the Wilcoxon signed-rank test when they were not, with the null rejected at p < .05.

The effect is reported three ways: the mean difference in unnecessary ON-time, the percentage reduction relative to manual monitoring, and an **estimated** energy saving computed as:

```text
Estimated energy saved (kWh) = avoided ON-time (hours) × declared wattage (W) / 1000
```

That estimate is indirect: it is not a metered kilowatt-hour reading and not a utility-bill calculation. Results are reported in Chapter 3.

Response time was a secondary operational indicator: the interval between a satisfied trigger and the actuator command or confirmation was recorded and summarized, and compared descriptively with any timed manual response. The study does not claim a controlled comparison of human response time. TAM data were analyzed descriptively, and the PEOU–PU relationship in Specific Problem 5 is reported as an association, not as the primary hypothesis.

#### Expert Ratings

Each evaluator provided one rating per ISO statement plus an overall rating. The analysis computed the mean and standard deviation for each characteristic and for the overall rating; no inferential test was applied because the panel was purposive and small, and the ratings were interpreted descriptively and compared with the functional test results.

#### Functional Test Data

Functional testing produced pass/fail outcomes for implemented features rather than survey scores, summarized by test case and feature and used to contextualize the TAM and ISO results. A feature that failed or required assistance was noted even when its acceptance rating was high.

#### Interpretation and Limits

The analysis has no qualitative thematic component; brief comments during testing were context for the quantitative results, not a coded dataset. The study does not compare SmartSaver against another system, so the results describe one prototype at one evaluation point and are limited to the implemented functions, the test settings, and the participants.

### Ethical Considerations

The study followed the institution's research ethics procedures and the privacy requirements of the Data Privacy Act of 2012 (Republic Act No. 10173, 2012), with attention to consent, privacy, safety, the researcher-participant relationship, and data handling.

#### Informed Consent and Voluntary Participation

All participants and expert evaluators were informed of the study's purpose, the procedures, the expected duration, and the use of results. They were told that participation was voluntary, that they could decline any item and withdraw at any time without penalty, and consent was obtained before testing began. Participants were also told that the History Server was not deployed, so they would not expect a live savings dashboard and would answer savings-related items with the correct understanding of the current build.

#### Privacy and Confidentiality

Names and signatures were collected only for consent and instrument administration, kept separate from the analysis file, and each respondent or evaluator was assigned a non-identifying code; reported results are aggregate and identify no individual, household, or evaluator. Only the data needed for the study were collected: the system records device states, sensor readings, and rule activity rather than conversations, but occupancy and appliance patterns can still reveal household habits, so those records were treated as confidential research data.

#### Safety in Household Testing

Household sessions were conducted with the researchers present. The prototype was limited to low-voltage direct-current assemblies and relay modules, with no permanent mains wiring and no mains current measurement. Participants were told to use only safe, supervised loads and to stop if any component felt hot, smelled unusual, or behaved unexpectedly. The researchers did not open walls, alter the distribution panel, or perform permanent electrical work; any device requiring more than the prototype setup was excluded rather than improvised.

#### Non-Household Adult Testing

The non-household session took place in a public community setting. Participation was voluntary and not tied to any academic or institutional benefit, participants were told they could leave at any point, and the researchers avoided pressure when a participant declined a task. Because participants were adults from outside the household and the researchers were students, the researchers explained that a negative evaluation would not affect them in any way, and the instrument was administered anonymously through codes rather than public responses.

#### Expert Evaluation

The five IT professionals participated as independent evaluators, were informed that ratings would be reported in aggregate and that their names would not appear, and were told that the History Server was not deployed. They were not asked to endorse the system: the instrument explicitly invited lower ratings where a characteristic was limited, and the researchers did not review or alter ratings after submission.

#### Conflict of Interest and Researcher Responsibility

The researchers developed SmartSaver, creating a potential conflict of interest in evaluating their own work. This was addressed by separating user and expert evaluation, using a fixed instrument, and reporting negative or limited results rather than only favorable ones. The researchers did not use their relationship with neighbors or outside participants to pressure participation; no payment, grade, or academic benefit was offered for a positive evaluation, and conclusions rest on the collected responses and test outcomes rather than the researchers' expectations.

#### Data Retention and Disposal

Paper forms were stored securely and electronic files in a password-protected workspace accessible only to the researchers, with identifiable consent forms separated from coded response files. Data will be retained only for the period the institution requires and then disposed of securely; aggregate results may be retained for reporting and publication.

### System Development Methodology

The study used the **Iterative Waterfall Model**. It keeps the structured waterfall phases — requirements analysis, design, implementation, testing, and deployment — but lets the researchers return to an earlier phase when testing exposes a defect, a missing requirement, or a design assumption that does not hold. This suited a hardware-software capstone in which the overall requirements were stable but implementation details changed as the prototype was tested.

#### Requirements Analysis

The requirements phase defined what the household needed and what the prototype could realistically provide: the household problem, the implemented parts, room-level sensing and switching, the rule structure, dashboard workflows, the security boundary, and the evaluation criteria. The scope and delimitation in Chapter 1 were the requirements boundary, with catalog-only parts, compound rules, and server-side reporting excluded or marked as planned.

#### Design

The design phase translated requirements into the Hub-and-module architecture, the ESP-NOW message flow, the parts registry, the rule model, the dashboard pages, and the data model, and it fixed the safety and security boundaries: the relay boots off, wireless modules do not parse commands, the dashboard requires a session, and the server link uses a shared API key. The design was documented before implementation but not frozen; when a choice created a testing problem, such as route matching, rule validation, or mobile layout, the researchers revised it and re-checked the affected requirements.

#### Implementation

Implementation produced the Hub firmware, the wireless module capabilities, the local dashboard, the rule engine, the pairing workflow, and the configuration and backup functions. The History Server was designed and partially implemented but not deployed. Work proceeded in small increments so each capability could be tested before the next: a new sensor or actuator was not complete until it could be paired, identified, read or controlled, and shown correctly on the dashboard.

#### Testing

Testing covered unit, integration, system, and user-acceptance levels: unit tests checked functions such as rule matching or command handling, integration tests the Hub-to-module and dashboard-to-Hub paths, system tests the complete household workflow, and user acceptance the representative tasks. A failed test was returned to the phase where it originated — a requirements ambiguity to requirements, a structural problem to design, a coding or wiring fault to implementation — and the corrected build was re-tested.

#### Deployment

Deployment covered the household and non-household prototype sessions and stayed within the safe, non-invasive boundary described in Chapter 1; server deployment was not completed.

#### Iteration and Feedback

The iterative loop was the defining feature of the methodology. Feedback from testing and from the adviser produced changes to the interface, the rule editor, the pairing flow, the backup and restore behavior, and the device presentation, each followed by regression testing of the affected functions. The loop also shaped the evaluation: the version evaluated was the one that survived the iterations, not an early prototype, and the remaining limitations were recorded rather than hidden.

#### Justification

The model was appropriate because the project needed both structure and correction. A pure waterfall would have made late hardware or usability discoveries expensive, while an informal build process would have left the requirements, design, and test evidence difficult to document. The model also matched the capstone timeline: each phase produced a reviewable artifact — requirements, design notes, firmware, test results, and instruments — and the final system traced back to them.

![Figure 2.2: Iterative Waterfall Model](figures/figure-2.2-iterative-waterfall.png)

*Figure 2.2. Iterative Waterfall Model.*

### Requirements Specifications and Analysis

The requirements were derived from the household problem, the scope and delimitation, and the capabilities the prototype could support safely. They are divided into functional requirements, describing what the system must do, and non-functional requirements, describing how well it must do it. Priority follows a must/should/could scale, and status distinguishes implemented functions from deferred server-side functions.

#### Requirements Specifications

##### Functional Requirements

**Table 2.3. Functional Requirements**

| ID | Requirement | Priority | Status |
|---|---|---|---|
| FR-01 | The Hub shall provide a captive-portal setup for Wi-Fi and dashboard credentials. | Must | Implemented |
| FR-02 | The dashboard shall require a valid username and password and shall issue a session for its HTTP API and WebSocket. | Must | Implemented |
| FR-03 | The Hub shall open a pairing window, list candidate wireless modules, and allow the occupant to assign a unique `mod_id`. | Must | Implemented |
| FR-04 | The Parts page shall let the occupant enable only the sensors and actuators physically connected to the system. | Must | Implemented |
| FR-05 | The dashboard shall show live sensor readings and the reported state of each actuator. | Must | Implemented |
| FR-06 | The occupant shall be able to switch an actuator manually, with a bounded override that temporarily suppresses automation. | Must | Implemented |
| FR-07 | The rule engine shall evaluate a single trigger and execute a single action, with a defined priority order when rules overlap. | Must | Implemented |
| FR-08 | Rule triggers shall support time, sensor threshold, and reported device state; actions shall support relay, buzzer, and remote module commands. | Must | Implemented |
| FR-09 | The system shall persist parts, rules, pairing, time zone, and preferences across a reboot. | Must | Implemented |
| FR-10 | Backup shall export parts, rules, pairing, time zone, and buzzer preferences while excluding Wi-Fi credentials and dashboard login; restore shall replace those data while preserving the current Wi-Fi and login. | Must | Implemented |
| FR-11 | The Config page shall provide Wi-Fi setup, dashboard login, clock and time zone, backup and restore, restart, and reset actions. | Should | Implemented |
| FR-12 | A relay shall boot in the OFF state, and wireless sensor modules shall not parse actuator commands. | Must | Implemented |
| FR-13 | The Hub shall forward readings, actuator transitions, and topology changes to the History Server when configured. | Could | Designed, not deployed |
| FR-14 | The History Server shall compute and display savings, per-appliance breakdown, payback progress, and health indicators. | Could | Designed, not deployed |

##### Non-Functional Requirements

**Table 2.4. Non-Functional Requirements**

| ID | Requirement | Priority | Status |
|---|---|---|---|
| NFR-01 | Interaction capability: an ordinary household occupant shall be able to complete setup, pairing, manual control, and rule creation with minimal assistance. | Must | Implemented |
| NFR-02 | Reliability: a module going offline, losing power, or being removed shall not disturb the rest of the installation. | Must | Implemented |
| NFR-03 | Reliability: persisted configuration and rules shall recover predictably after a power interruption. | Must | Implemented |
| NFR-04 | Security: dashboard access shall require credentials, and the Hub-to-server link shall use a shared API key. | Must | Implemented |
| NFR-05 | Security limitation: ESP-NOW traffic shall be documented as unencrypted in this version, and deployment shall be restricted to a trusted home network. | Must | Documented limitation |
| NFR-06 | Performance: sensor evaluation, rule evaluation, and actuator dispatch shall be responsive enough for household monitoring and control. | Must | Implemented |
| NFR-07 | Compatibility: the dashboard shall work on the browsers and screen sizes a household is likely to use, and the wireless modules shall operate on the 2.4 GHz band. | Should | Implemented |
| NFR-08 | Maintainability: capabilities shall be separated so that a new sensor or actuator can be added without rewriting unrelated parts. | Should | Implemented through capability codes |
| NFR-09 | Flexibility: the system shall be installable in a different dwelling by adding or removing modules and changing configuration, without redesigning the Hub. | Should | Designed |
| NFR-10 | Affordability: the build shall use commercially available off-the-shelf modules rather than custom-manufactured hardware. | Should | Implemented |
| NFR-11 | Safety: the prototype shall use low-voltage assemblies, avoid permanent mains wiring, and keep relays OFF at boot. | Must | Implemented |

#### Requirements Analysis

The primary stakeholder is the household occupant, who needs visibility, manual control, and automation without learning the protocol or device identifiers. The researchers are secondary stakeholders because they need a testable, documentable system, and the expert evaluators are external reviewers of quality rather than users of the household workflow.

The requirements were shaped by four constraints: the system serves a single household, so multi-user roles and organizational permissions were excluded; the rule engine is limited to one trigger and one action so behavior remains understandable and testable; the ESP-NOW build does not encrypt wireless traffic, so security is limited to dashboard access, server authentication, and trusted-network deployment; and the History Server is not deployed, so reporting requirements are marked as designed rather than evaluated.

The main requirement conflict is between local control and server-side analytics, resolved by making the Hub independent of the server: local monitoring, rules, and control continue when the server is unavailable, so the server is an optional reporting layer rather than a dependency of core household functions.

Priority was set by household risk. Safety and local control are must-have because a failure could leave a load switched incorrectly or a user unable to intervene. Backup, configuration, and usability are should-have because they affect maintenance and adoption. Server reporting is could-have because the household can still track and control loads without it.

The requirements were checked against the scope and the statement of the problem before implementation: FR-01 to FR-04 support setup and pairing, FR-05 to FR-08 support tracking and automated control, FR-09 to FR-11 support management and recovery, and FR-12 to NFR-11 support safety and quality. FR-13 and FR-14 remain traceable to the planned reporting objective but are not counted as evaluated functions.

### Logical Specifications

The logical specification describes the system independently of its wiring and physical placement: its main components, the workflows connecting them, the rules that constrain behavior, and the data entities it stores.

#### Logical Architecture

SmartSaver has four logical components:

1. **Hub** — the controller that owns the parts registry, the rules, the device records, the session state, and the local dashboard.
2. **Wireless module** — a remote sensing or switching node that reports readings or actuator state and receives commands over ESP-NOW.
3. **Dashboard** — the browser interface served by the Hub for setup, pairing, monitoring, control, rules, and configuration.
4. **History Server** — an optional reporting component that receives readings and topology changes and computes savings and health metrics; designed but not deployed.

The Hub is the single point of coordination: a module does not talk directly to the dashboard, and the dashboard does not talk directly to a module, which keeps the trust boundary and the state model in one place.

#### System Workflows

**Setup and authentication.** The occupant connects to the setup network, provides home Wi-Fi credentials and dashboard login, and reboots the Hub; the dashboard then requires a valid session before any part, rule, or configuration data is exposed.

**Discovery and pairing.** An unpaired module broadcasts a discovery message, the Hub opens a pairing window and lists the candidate, the occupant assigns a unique `mod_id`, and the Hub sends the assignment; the module keeps that identity for the session and is re-registered automatically on later Hub boots.

**Part enablement.** The occupant enables only the parts physically connected; wired parts take effect after a Hub restart because the hardware registry is rebuilt at boot, while wireless parts are managed through pairing records.

**Monitoring and manual control.** The Hub evaluates sensor readings and actuator reports and publishes their state to the dashboard; a manual switch creates a bounded override, and automation for that actuator is suppressed until the override expires or is cleared.

**Rule evaluation and priority.** A rule has one trigger and one action; when a trigger is satisfied the engine issues the action unless a higher-priority rule or an active override takes precedence, so the result is one command per target rather than a race between rules.

**Backup and restore.** Backup exports parts, rules, pairing, time zone, and buzzer preferences but excludes Wi-Fi credentials and dashboard login; restore replaces the exported categories while preserving the current Wi-Fi and login.

**Reporting.** When the History Server is available, the Hub forwards readings, actuator transitions, and topology changes, and the server integrates actuator runtime with the declared baseline, power rating, and tariff to produce savings and health reports. This workflow is designed but not evaluated in the current deployment.

#### Data Flow

The primary data flow is:

```text
sensor or module state → Hub → dashboard
dashboard command or rule action → Hub → module → state confirmation → Hub → dashboard
```

A sensor reading enters the Hub, is associated with a part, and becomes available to the rule engine and the dashboard. An actuator command leaves the Hub, reaches the module, and returns as a state confirmation, which records what the actuator actually did rather than only what was commanded.

The secondary flow is the **future reporting path**:

```text
Hub → History Server → estimated savings and health reports
```

It is one-way from the Hub's perspective and inactive in the current deployment; because the Hub does not depend on the server for local control, the server can remain undeployed without stopping household functions.

#### Business Rules

The logical behavior is constrained by the following rules:

- A rule has exactly one trigger and one action.
- When several rules target the same actuator, priority determines which command is issued.
- A manual override temporarily suppresses automation for that actuator.
- A relay boots in the OFF state.
- A wireless sensor module does not parse actuator commands.
- Only enabled and physically present parts participate in monitoring and automation.
- A catalog-only part remains visible but cannot be evaluated as working hardware.
- Backup excludes Wi-Fi provisioning and dashboard login.
- Restore preserves the current Wi-Fi and login while replacing parts, rules, pairing, and preferences.
- The History Server is optional; local control continues when it is unavailable.

#### Data Entities and Relationships

**Table 2.5. Logical Data Entities and Relationships**

| Entity | Key attributes | Relationship |
|---|---|---|
| Part | part ID, kind, capability, display name, enabled state | A part may be referenced by many rules and many readings |
| Device | MAC address, `mod_id`, module type, last-seen time | A paired device exposes one part capability |
| Rule | rule ID, trigger part and state, action part and command, priority, enabled state | A rule references one trigger part and one action part |
| Reading | part ID, value, timestamp | Many readings belong to one part |
| Preference | time zone, buzzer setting, UI preference | One active preference set per Hub |
| Server record | device, part, reading, topology, derived savings | Planned; populated only when the server is deployed |

The Hub stores the operational entities in its local registry and rule files. The History Server, when deployed, is planned to store the reporting entities in SQLite, with savings records derived from readings and actuator transitions rather than entered directly by the user.

#### Inputs and Outputs

The logical inputs are sensor readings, actuator state reports, pairing candidates, user commands, rule definitions, and configuration values. The logical outputs are dashboard state, actuator commands, pairing assignments, validation messages, backup files, and, when the server is deployed, savings and health reports.

Pin assignments, module wiring, and enclosure details belong to the physical specification, so the logical model remains valid if the hardware is replaced by an equivalent module.

The Level 0 diagram identifies the Hub as the single process, the occupant, sensors, actuators, and the planned History Server as external entities, and the local registry as data store D1, providing the context view for the Level 1 flow in Figure 2.4.

![Figure 2.3: DFD Level 0 context diagram for SmartSaver](figures/figure-2.3-dfd-level-0.png)

*Figure 2.3. DFD Level 0 (context diagram), showing the Hub process, external entities, and local data store.*

![Figure 2.4: Logical data-flow diagram (Level 1)](figures/figure-2.3-logical-data-flow.png)

*Figure 2.4. Logical data-flow diagram (Level 1).*

### Physical Specifications

The physical specification describes the hardware, power, network, storage, and deployment environment that realize the logical design. The prototype uses commercially available development boards and modules assembled on breadboard and prototype wiring, with no custom-manufactured hardware.

#### Hub Hardware

The Hub is an **ESP32 Dev Module** on the classic 30-pin DevKit V1 footprint, powered from an enclosed **12 V, 5 A AC-to-DC supply** connected to a 240 V outlet through a **DC-DC buck converter set to 5 V**. The 5 V rail powers the ESP32 and the sensors that require 5 V, while the ESP32's own 3.3 V rail powers the 3.3 V parts. All devices share a common ground.

**Table 2.6. Hub GPIO Assignments**

| Function | Module | Hub GPIO | Direction | Notes |
|---|---|---:|---|---|
| Motion sensing | RCWL-0516 | 5 | Input | HIGH while motion is detected |
| Climate sensing | DHT11 | 4 | Input | 10 kΩ pull-up to 3V3 when the sensor is bare |
| Light sensing | LM393 photoresistor module, AO | 34 | Analog input | Analog output from the LDR divider; threshold applied in firmware |
| Real-time clock | DS3231 | 21 (SDA), 22 (SCL) | I²C | Address `0x68`; battery-backed time source |
| Buzzer | Active buzzer | 26 | Output | Steady HIGH while sounding; boots LOW |
| Power | 5 V rail from buck converter; 3.3 V from ESP32 | — | — | 12 V supply → 5 V buck → ESP32 and 5 V sensors; 3.3 V for 3.3 V parts; common ground |

The light sensor is the **LM393 photoresistor module**, not a bare photoresistor; its analog output is read on GPIO 34 with `analogRead()`, and the light threshold is applied in firmware rather than on a trimpot. The DHT11 uses a single-wire data connection, and the DS3231 shares the I²C bus at the default address.

#### Wireless Module Hardware

Each wireless module is an **ESP32-C3 Dev Module** flashed with exactly one capability: a module is either a sensor or a switch, never both.

**Table 2.7. Wireless Module GPIO Assignments**

| Capability | Sensor or actuator | Module GPIO | Notes |
|---|---|---:|---|
| Motion | RCWL-0516 | 3 | Sensor-only build; module transmits readings and does not parse actuator commands |
| Switch | 2-channel relay board | 3 (IN1), 4 (IN2) | Active HIGH; both channels driven together as one logical switch; extension-type variant |
| Switch | 1-channel relay board | 3 (IN1) | Active HIGH; single channel; pull-chain socket variant |
| IR emitter | IR LED scaffold | 5 | Reserved; not implemented in this version |

The relay boards have 5 V coils but 3.3 V-compatible logic inputs, and their COM/NO/NC contacts are dry and isolated from the ESP32. The switched load is a **low-voltage test load**; mains switching is outside the study's scope and would require a qualified electrician.

#### Power and Safety

Mains voltage is limited to plugging the enclosed supply into a wall outlet: there is no exposed mains wiring, no panel work, and no mains switching by the prototype, and the 12 V and 5 V outputs are the working voltages on the bench.

The wiring follows four safety rules: no 5 V signal connects directly to an ESP32 GPIO; the relay coil is never driven directly from a GPIO; the relay boots OFF; and the light module's AO output is kept within the 3.3 V ADC range or divided before reaching the Hub.

The wired sensors use **quick connectors** rather than loose header pins, with standardized connector orientation and VCC/GND order so that a sensor cannot be plugged in with reversed polarity. Data leads are color-coded to the corresponding Hub GPIO, which makes the signal path readable during assembly and checking and protects the sensors from reverse-polarity damage.

#### Network Infrastructure

The Hub joins the household's **2.4 GHz Wi-Fi** and serves the dashboard at `smartsaver.local` or its assigned IP address. The wireless modules communicate over **ESP-NOW** on the Hub's operating channel: discovery hops across channels 1-11, and once a module receives the Hub's acknowledgement it locks to the Hub's channel and registers as a peer.

ESP-NOW traffic is unencrypted because the broadcast discovery frames cannot use the multicast encryption key in this build, so the pre-shared and local master keys remain defined but disabled and the deployment is restricted to a trusted home network.

#### Storage and Software Environment

The Hub stores operational data in local flash: the parts registry, the rules, the paired-device records, and the configuration and preferences. The firmware is built with the Arduino IDE and the ESP32 Arduino core, and the dashboard is served as embedded HTML, CSS, and JavaScript rather than a separate web application. The History Server, when deployed, is designed as a Python standard-library service with a SQLite database holding devices, parts, readings, topology changes, and derived savings.

#### Physical Architecture

Physically, SmartSaver is a **star topology** with the Hub at the center: wired sensors and the buzzer connect directly to the Hub, wireless modules connect over ESP-NOW, and the dashboard connects over household Wi-Fi. Each module is self-contained and can be placed in the room where its sensor or load is located, subject to power and radio range. A room can be added by placing and pairing a module, and a module can be removed without rewiring the Hub, so the Hub remains the single controller and the single point of configuration.

![Figure 2.5: Physical architecture showing the SmartSaver Hub, wired parts, router, and wireless parts](figures/figure-2.4-physical-architecture.png)

*Figure 2.5. Physical architecture showing the SmartSaver Hub connected to the wired parts, the router, and the wireless parts.*

Four module-level schematics document the physical plan. They show power and signal paths rather than a custom printed circuit board, because the prototype uses off-the-shelf modules and quick connectors; they are functional references, not to-scale electrical drawings. The four diagrams are followed by the second relay variant, whose drawing is still to be supplied.

**Hub power distribution.** A 240 V AC mains input feeds an enclosed 12 V, 5 A AC-to-DC supply in a ventilated metal case, whose output passes through an XL4016 step-down module set to 5 V. That rail is the only supply in the Hub: it feeds the ESP32 board, the wired sensors, and three dock charging ports for the wireless modules. Each dock draws about 1 A and the Hub itself roughly 2 to 3 A, so the total load stays inside the module's rated output even with all three modules charging.

![Figure 2.6: Hub power distribution schematic](figures/figure-2.6-hub-power-schematic.png)

*Figure 2.6. Hub power distribution: mains input, 12 V 5 A supply, XL4016 step-down to the 5 V rail, and the dock and Hub branches.*

**Hub sensor wiring.** The ESP32 DevKit V1 supplies 3.3 V to the DHT11, the DS3231 real-time clock, and the LM393 photoresistor module, and all the wired parts share a common ground. The RCWL-0516 is the exception: it requires 5 V, so it is powered from the step-down rail and only its output returns to the board, on GPIO 5. The RTC shares the I²C bus on GPIO 21 and 22, the light sensor reads on the analog input at GPIO 34, and the active buzzer is driven from GPIO 26.

![Figure 2.7: Hub sensor and GPIO wiring schematic](figures/figure-2.7-hub-sensor-schematic.png)

*Figure 2.7. Hub sensor wiring: ESP32 DevKit connections to the RCWL-0516, DHT11, LM393 light sensor, DS3231 RTC, and the 3.3 V and ground rails.*

**Extension-type relay node.** A salvaged phone charger converts 240 V AC to 5 V and powers the ESP32-C3 over a micro-USB cable, and the same rail feeds the relay coils. The two channels are driven from the module's GPIO inputs, and their dry contacts are wired to an extension socket, so the socket becomes a switched outlet. The control side stays electrically isolated from the contacts.

![Figure 2.8: Wireless relay extension-type schematic](figures/figure-2.8-wireless-relay-schematic.png)

*Figure 2.8. Wireless relay, extension type: 2-channel relay contacts, extension socket, ESP32-C3 control inputs, and the 5 V supply derived from the salvaged phone charger.*

**Motion node.** A single 18650 cell feeds a TP4056-class charge and protection board, whose output drives a boost converter that raises the cell's 3.7 V to the 5 V the ESP32-C3 accepts. The RCWL-0516 is powered from the same rail and returns its output on GPIO 3. A slide switch isolates the cell from the converter when the module is stored or serviced; it belongs to the built module but is left out of the drawing so the power path stays readable.

![Figure 2.9: Wireless motion schematic](figures/figure-2.9-wireless-motion-schematic.png)

*Figure 2.9. Wireless motion module: battery, charger, 3.7 V-to-5 V boost, ESP32-C3, and RCWL-0516 signal path.*

**Pull-chain relay variant.** The second relay variant reuses a pull-chain lamp holder that also carries a 2-pin AC outlet. The spring-actuated bridging mechanism that the chain normally operates was removed and its two contact ends were soldered together and routed through a single-channel relay, so the lamp is switched by the relay rather than by the chain while the holder's outlet stays permanently live. As with the extension type, a salvaged phone charger plugged into that outlet supplies 5 V to an ESP32-C3, which powers the relay coil and drives it. The original housing and lamp fitting are retained, which is what makes the variant suitable for retrofitting an existing fixture.

![Figure 2.10: Modified pull-chain relay socket](figures/figure-2.10-pullchain-relay-socket.png)

*Figure 2.10. Modified pull-chain relay socket: bridged holder routed to a single-channel relay, with the ESP32-C3 powered from the holder's 2-pin outlet through a salvaged phone charger.*

### System Design

The system design translates the requirements and logical specifications into an architecture, a data design, process flows, and an interface, and records the rationale for the main design choices so the implementation can be traced back to the problem and the theoretical framework.

#### Architectural Design

SmartSaver uses a local-first, hub-and-module architecture: the Hub owns the state, rules, device records, and dashboard, wired parts connect directly, wireless modules connect over ESP-NOW, and the browser dashboard connects over household Wi-Fi. The architecture separates four concerns:

- **Sensing and actuation** are distributed to the parts and modules closest to the room.
- **Coordination and rule evaluation** are centralized in the Hub.
- **Presentation** is handled by the browser dashboard.
- **Historical reporting** is delegated to the optional server.

This separation keeps the control loop short and the system understandable: a module reports, the Hub decides, and the dashboard shows the result.

#### Data and Database Design

The Hub stores operational data in local flash as structured records: the parts registry, the automation rules, the paired-device records, and the configuration and preferences. These records are small, read frequently, and rewritten only when the configuration changes; they are not a relational database, and the paper does not describe them as one.

The History Server is designed around a SQLite database with the following logical entities:

**Table 2.8. System Data Entities and Relationships**

| Entity | Purpose | Key relationships |
|---|---|---|
| Device | Stores a paired module's identity and last-seen state | One device exposes one part capability |
| Part | Stores the part type, capability, display name, and enabled state | One part has many readings and may be referenced by many rules |
| Rule | Stores one trigger, one action, priority, and enabled state | A rule references one trigger part and one action part |
| Reading | Stores timestamped sensor or actuator values | Many readings belong to one part |
| Topology | Stores pairing and checklist changes | References devices and parts |
| Settings | Stores time zone, tariff, baseline, and preference values | One active configuration per deployment |
| Derived savings | Planned store of estimated runtime, energy, and cost savings | Derived from readings, actuator transitions, and settings; not deployed |

The planned savings records are derived from readings, actuator transitions, and settings rather than entered directly, because savings are treated as an estimated future output rather than a measured electrical quantity. The local Hub remains the source of operational state, and the server is a future reporting layer.

![Figure 2.11: Entity relationship diagram](figures/figure-2.5-entity-relationship-diagram.png)

*Figure 2.11. Entity relationship diagram.*

#### Process Design

The main processes are designed as short, observable flows.

**Table 2.9. Process Design**

| Process | Trigger | Output |
|---|---|---|
| Setup | First boot or Wi-Fi change | Hub joins the home network; dashboard credentials stored |
| Login | Dashboard access | Authenticated session; dashboard data available |
| Pairing | Occupant opens the pairing window and a module announces itself | Candidate listed; `mod_id` assigned; device record created |
| Part enablement | Occupant toggles a part and applies | Registry rebuilt; part becomes active after restart |
| Monitoring | Sensor or actuator report | State updated on the dashboard; reading recorded |
| Rule evaluation | Time tick, sensor change, or device-state change | One action command per target, subject to priority |
| Manual override | Occupant switches an actuator | Bounded override; automation suppressed for that target |
| Backup and restore | Occupant downloads or uploads a backup | Parts, rules, pairing, and preferences transferred; Wi-Fi and login preserved |
| Reporting | Hub forwards to the server, when deployed | Savings and health views computed by the server |

The rule-evaluation flow deserves emphasis: the engine does not run every rule as an independent actor but resolves the applicable rules, applies priority, and issues one command per target, which prevents two rules from fighting over the same relay and keeps the resulting state explainable.

#### Interface Design

The dashboard is a mobile-first control surface with four pages — **Home**, **Parts**, **Rules**, and **Config** — a bottom navigation bar that keeps them reachable on a phone, and a header carrying connection status, the analytics shortcut, and the theme toggle.

![Figure 2.12: Home page showing live sensor and actuator state.](figures/figure-2.6-home-page.png)

*Figure 2.12. Home page showing live sensor and actuator state.*

**Home.** One card per active part: sensor cards show the latest reading, and actuator cards show On and Off controls and the remaining override time, so the occupant can see what is active at a glance without opening a detail view.

![Figure 2.13: Parts page. (A) Pairing window and paired modules; (B) parts catalog with enabled sensors and unimplemented actuator entries.](figures/figure-2.7-parts-page.png)

*Figure 2.13. Parts page. (A) Pairing window and paired modules; (B) parts catalog with enabled sensors and unimplemented actuator entries.*

**Parts.** The Parts page defines and connects the sensors, devices, and modules attached to the system. Sensors and actuators are separated into two columns of toggle cards; each card names the part, describes what it does, and marks unimplemented catalog items so the occupant does not enable hardware that is not present. The pairing window sits on the same page because pairing and part enablement are closely related tasks.

![Figure 2.14: Rules page with active rules and predefined rule categories.](figures/figure-2.8-rules-page.png)

*Figure 2.14. Rules page with active rules and predefined rule categories.*

**Rules.** Predefined rule bundles are grouped by category, and active rules are listed with their trigger, action, priority, and enabled state, so the occupant can inspect what the automation will do before trusting it. The list scrolls after a short set of cards to keep the page compact.

![Figure 2.15: Custom-rule wizard, step 1: naming the rule.](figures/figure-2.9-custom-rule-wizard.png)

*Figure 2.15. Custom-rule wizard, step 1: naming the rule.*

**Custom-rule wizard.** Four steps — name, trigger, action, and review. The review step exists because the rule model is deliberately small: the user confirms the single trigger and single action before saving.

![Figure 2.16: Config page with six configuration tiles.](figures/figure-2.10-config-page.png)

*Figure 2.16. Config page with six configuration tiles.*

**Config.** Six tiles: Wi-Fi, dashboard login, clock and time zone, backup and restore, restart, and reset. Destructive actions are grouped and labeled so that a routine configuration change is not confused with a reset.

![Figure 2.17: Login screen for the local Hub dashboard.](figures/figure-2.11-login-screen.png)

*Figure 2.17. Login screen for the local Hub dashboard.*

**Login.** The login screen is a dedicated state of the same interface rather than a separate application, using the same visual language, a labeled username and password form, a status area, and a theme toggle. Error messages distinguish an invalid sign-in from an unreachable Hub, so the user knows whether to retry or check the connection.

![Figure 2.18: First-run setup page for Wi-Fi and dashboard credentials.](figures/figure-2.12-setup-page.png)

*Figure 2.18. First-run setup page for Wi-Fi and dashboard credentials.*

**Setup.** The setup page is the first-run captive portal for the home Wi-Fi credentials and the initial dashboard login; it is limited to provisioning, and backup and restore live in Config rather than on the setup page.

#### Design Rationale

The interface design follows the cognitive-load argument in Chapter 1: reduce extraneous decisions, keep status visible, and avoid making the occupant reconstruct system state from memory. The automation design follows bounded rationality: the system carries routine decisions while the occupant retains manual override and configuration control. Separating local control from server reporting follows the TAM concern with usefulness and ease of use: the system must remain useful even when the optional reporting layer is absent.

The design also preserves transparency. Automation is not hidden behind a black box: the rule list, active state, and override countdown show why the system acted, which matters for trust and debugging and keeps the system consistent with the study's rule-based, inspectable scope.

### System Implementation

Implementation moved the design from the bench to the household and non-household sessions in controlled stages: assemble and test the hardware, configure the Hub, pair the modules, enable only the physically present parts, run the system in the intended rooms, and evaluate it before considering any wider rollout.

#### Deployment Strategy

The deployment followed five stages:

1. **Bench assembly and firmware loading.** The Hub, wired sensors, buzzer, and wireless modules were assembled and powered on the bench; firmware was flashed, the serial log was checked, and each module was confirmed to boot with its intended capability.
2. **Hub configuration.** The Hub was connected to the household Wi-Fi through the setup page, dashboard credentials were created, and the time zone and RTC were configured.
3. **Module pairing and part enablement.** The pairing window was opened, each module was assigned a unique `mod_id`, and only the parts physically connected were enabled; wired parts were applied through a Hub restart, while wireless parts were managed through pairing records.
4. **Household pilot.** The configured system was placed in the test rooms, the six household participants were oriented, and the representative tasks were performed in the actual household setting.
5. **Non-household adult demonstration and expert evaluation.** The same prototype was used for the 20-participant community session, which tested first-time use, and for the five IT professionals' inspection against the full ISO/IEC 25010 instrument.

The History Server was not part of the deployment: its design and partial implementation remained outside the operational rollout, so deployment covered the local Hub, dashboard, wireless modules, and wired parts only.

#### Configuration and Safety Checks

Before each session the researchers checked the 12 V supply, the 5 V buck output, common ground, sensor polarity, relay boot state, and dashboard login. The relay was confirmed OFF at boot, the light module's analog output was checked against the expected range, and the buzzer was tested without leaving it active. Quick connectors were checked against the standard pin order, each color-coded data lead was confirmed against its Hub GPIO, and the system operated only with low-voltage test loads.

The dashboard configuration was also checked — connection status, active parts, rule list, override countdown, and backup and restore controls — and a backup was downloaded after configuration so that the working setup could be restored if a later change failed.

#### User Orientation

Orientation used the 15-step user guide: the researcher explained the Hub, the paired modules, the dashboard pages, and the difference between manual control and automation, then the participant performed the tasks of signing in, reading the Home page, identifying a paired module, switching a load, creating a rule, applying an override, and checking Config. The orientation was task-based rather than lecture-based: the participant operated the system while the researcher observed and answered questions, which brought the session closer to actual use and exposed the interface's labels, status messages, and error states.

#### Rollout

The rollout was limited to the study's test deployment: six household occupants used the system in their homes, 20 non-household adults in a guided community session, and five IT professionals evaluated it separately. There was no mass distribution, no multi-household installation, and no server deployment.

The rollout was also non-invasive: the Hub and modules were placed in the rooms, the relay switched a low-voltage test load, no walls, outlets, or distribution panels were modified, and the system could be removed without restoring the house to a previous electrical state.

#### Operational Handover

At the end of each session the participant was shown how to sign in, view live state, switch a load manually, clear an override, and open the rule list, and was told that savings reporting was a planned capability rather than a live dashboard. The handover materials were the user guide and the configured Hub, so the participant could repeat the same tasks without the researcher present; backup and restore were demonstrated as the recovery path for configuration changes.

#### Implementation Limits

The implementation did not include OTA firmware updates, a mobile application, a deployed History Server, or a full home electrical installation. It is a working prototype for household evaluation, not a manufactured consumer product, and those limits are carried into the evaluation rather than hidden.

### Tools and Technologies Used

The project used commercially available hardware and standard development tools; no custom-manufactured board, specialized industrial controller, or licensed software was required.

#### Hardware Development Tools

**Table 2.10. Hardware Development Tools**

| Tool or component | Role in the study | Notes |
|---|---|---|
| ESP32 Dev Module | Hub controller | Classic 30-pin DevKit V1 form factor; Wi-Fi, processing, GPIO, and local dashboard hosting |
| ESP32-C3 Dev Module | Wireless module controller | One capability per board; USB CDC enabled for serial output |
| DS3231 RTC | Time source | I²C at `0x68`; battery-backed clock for time-based rules |
| RCWL-0516 | Motion sensing | Wired on the Hub and as a wireless module capability |
| DHT11 | Temperature and humidity sensing | Single-wire digital sensor; 10 kΩ pull-up when bare |
| LM393 photoresistor module | Light sensing | Analog AO output; threshold applied in firmware |
| Active buzzer | Local audible output | GPIO 26; steady HIGH while sounding |
| 5 V relay module | Load switching | Two channels driven together; dry contacts; low-voltage test load |
| 12 V, 5 A AC-to-DC supply | Hub power | Enclosed supply connected to a 240 V outlet |
| DC-DC buck converter | 5 V rail | Set to 5 V; feeds the ESP32 and 5 V sensors |
| Quick connectors and color-coded leads | Sensor connection | Standardized polarity and data-lead color to reduce wiring errors |
| Breadboard and prototype wiring | Assembly | Low-voltage direct-current prototype only |
| Micro-USB and USB-C cables | Power and programming | Hub and module connection to the development machine |

The development machine was an ordinary laptop with a USB port and a browser; the practical minimum is a 64-bit operating system, at least 4 GB of RAM, and enough free storage for the Arduino IDE, board support, and libraries.

#### Bill of Materials and Prototype Cost

The prototype cost was estimated from the component list rather than a retail quotation. Amounts are indicative Philippine peso prices from the project's cost template and should be checked against supplier receipts before being treated as final.

**Table 2.11. Bill of Materials and Prototype Cost**

| Device / component | Qty | Unit cost (PHP) | Subtotal (PHP) | Notes |
|---|---:|---:|---:|---|
| **Hub** | | | | |
| ESP32 Dev Module | 1 | 450 | 450 | Hub controller |
| Enclosure | 1 | 150 | 150 | Hub housing |
| RCWL-0516 motion sensor | 1 | 80 | 80 | Wired motion input |
| DHT11 climate sensor | 1 | 120 | 120 | Temperature and humidity |
| LM393 photoresistor module | 1 | 30 | 30 | Analog light input |
| DS3231 RTC | 1 | 150 | 150 | Time source |
| Active buzzer | 1 | 40 | 40 | Local alert |
| **Hub subtotal** | | | **1,020** | Excludes Hub power chain |
| 12 V, 5 A supply, buck converter, connectors, and wiring | 1 set | ___ | ___ | Hub power; supplier-dependent |
| **Wireless Motion** | | | | |
| ESP32-C3 Dev Module | 1 | 250 | 250 | Motion node controller |
| RCWL-0516 motion sensor | 1 | 80 | 80 | Wireless motion input |
| **Wireless motion subtotal** | | | **330** | Excludes power kit |
| Wireless power kit | 1 kit | ___ | ___ | Battery, holder, charger, boost, buck, switch, wiring, enclosure |
| **Wireless Relay — Extension Type** | | | | |
| ESP32-C3 Dev Module | 1 | 250 | 250 | Relay node controller |
| 5 V relay module | 1 | 120 | 120 | Two channels driven together |
| **Extension relay subtotal** | | | **370** | Excludes charger and extension hardware |
| Salvaged phone charger | 1 | — | — | 240 V to 5 V; reused, no purchase cost; powers the ESP32-C3 over micro-USB |
| Extension cord/outlet | 1 | ___ | ___ | Relay enclosure and switched outlet |
| **Wireless Relay — Modified Pull Chain Socket** | | | | |
| ESP32-C3 Dev Module | 1 | 250 | 250 | Relay node controller |
| 5 V relay module | 1 | 120 | 120 | Single channel; switches the lamp in the holder |
| **Pull-chain relay subtotal** | | | **370** | Excludes charger and socket hardware |
| Salvaged phone charger | 1 | — | — | 240 V to 5 V; reused, no purchase cost; powers the ESP32-C3 over micro-USB |
| Pull-chain socket | 1 | ___ | ___ | Modified socket and enclosure |
| **Miscellaneous and Build Support** | | | | |
| Small parts, consumables, fabrication tools, and first two casing iterations | 1 lot | 2,000 | 2,000 | Screws, standoffs, headers, wire, solder, heat-shrink, tape, adhesive, tools, and two casing iterations |
| **Known device total, both relay variants** | | | **2,090** | Excludes Hub power, one motion power kit, extension hardware, and socket hardware |
| **Known prototype total including miscellaneous support** | | | **4,090** | Device total plus ₱2,000 miscellaneous and build support |

The wireless power kit is listed once, for the motion node, and contains an 18650 Li-ion cell and holder, a TP4056-class charger/protection board, a 3.7 V → 5 V boost converter, a 5 V → 3.3 V buck converter, a slide switch, wiring and connectors, and a module enclosure. The two relay nodes run from salvaged phone chargers and carry no battery kit. Prices are left blank until supplier quotes are confirmed.

The known total is **₱4,090**: ₱2,090 in devices for the Hub and three nodes, plus a **₱2,000 miscellaneous and build-support lot** covering screws, standoffs, headers, wire, solder, heat-shrink, tape, adhesive, fabrication tools, and two casing iterations. The lot is a one-time prototype cost, not a per-unit cost; tools and some consumables are reused, so it should not be multiplied per room.

The incremental cost of a relay room is about **₱370** before its charger and enclosure hardware, and a motion room about **₱330** before its power kit. The motion power kit is the dominant unknown because it includes the cell, charger, and two converters.

Costing excludes shipping, taxes, labour, and server hosting; because the History Server is not deployed, its monthly hosting cost is not part of the prototype total, and no labour is assigned because the build was a student prototype.

#### Software Development Tools

**Table 2.12. Software Development Tools**

| Tool | Role | Notes |
|---|---|---|
| Arduino IDE 2 | Firmware development and upload | Used for both the Hub and the wireless modules |
| ESP32 Arduino core 3.3.x | Board support | Reference version 3.3.x; not auto-updated across major versions |
| ArduinoJson 7.x | JSON serialization | Used for device, part, rule, and protocol messages |
| ESP Async WebServer and Async TCP | Local dashboard server | ESP32Async libraries |
| RTClib by Adafruit | RTC access | Pulls in Adafruit BusIO |
| DHT sensor library by Adafruit | Climate sensor access | Pulls in Adafruit Unified Sensor |
| LittleFS | Local storage | Parts, rules, device records, and preferences |
| HTML, CSS, and JavaScript | Dashboard | Embedded in the Hub firmware and served to the browser |
| Browser developer tools | Interface checking | Used for layout, console, and responsive checks |
| Python 3 standard library | History Server design | No third-party framework |
| SQLite | History Server storage | Planned reporting database; not deployed |
| Ubuntu 24.04, systemd, and UFW | Server environment | Designed deployment target; not part of the current evaluation |

The build used the **Minimal SPIFFS (1.9 MB APP with OTA / 128 KB SPIFFS)** partition scheme on the Hub because the application outgrew the default 1.2 MB app slot; upload speed was set to 921600 with a 115200 fallback, and the serial monitor ran at 115200.

#### Database and Storage Tools

The Hub uses LittleFS for small JSON records — the parts registry, rules, paired-device records, and configuration — which is sufficient because they are small and rewritten only when configuration changes. The History Server design uses SQLite for readings, devices, parts, topology, settings, and derived savings; SQLite was chosen because it is file-backed, needs no separate database server, and fits a small standard-library Python service.

#### Network and Deployment Tools

The local network uses household 2.4 GHz Wi-Fi for the dashboard and ESP-NOW for Hub-to-module communication. The History Server's design target is a single DigitalOcean droplet running Ubuntu 24.04, with systemd for process supervision and UFW for port restriction; that deployment is not part of the current evaluation.

#### Why These Tools

The tool set was chosen for availability, cost, and fit: the ESP32 family provides Wi-Fi, processing, and GPIO on an inexpensive board, the sensors are off-the-shelf modules, the Arduino IDE and libraries are widely documented, and the dashboard uses standard browser technology rather than a separate application stack. The History Server uses the Python standard library and SQLite to avoid external dependencies, although its deployment remains pending.

### Schedule Timeline

The work was intermittent across both semesters because of other subjects and part-time jobs, so the week ranges below are estimates rather than a record of continuous effort.

#### 3rd Year, 2nd Semester — Estimated 15 Weeks

**Table 2.13. Third-Year, Second-Semester Schedule**

| Week | Main activity | Output |
|---|---|---|
| 1–2 | Problem scoping and initial literature search | Working problem statement |
| 3–4 | Literature review and research gap | Draft review and gap |
| 5–6 | Requirements, scope, and design | Requirements and Hub-and-module design |
| 7–8 | Single-module hardware build | One Hub and one working module |
| 9–10 | Basic firmware and demonstration | Sensor or command path working |
| 11–12 | Proposal writing and rehearsal | Proposal manuscript and demo script |
| 13 | Proposal defense | One-week panel demonstration and feedback |
| 14–15 | Documentation and revision planning | Revision list carried into the next semester |

#### 4th Year, 1st Semester — Estimated 14 Weeks

**Table 2.14. Fourth-Year, First-Semester Schedule**

| Week | Main activity | Output |
|---|---|---|
| 1–2 | Full hardware assembly | Hub, wired parts, and multiple modules |
| 3–4 | Core firmware | Parts registry, pairing, sensing, actuator control |
| 5–6 | Dashboard development | Home, Parts, Rules, Config, login |
| 7–8 | Rule engine and overrides | Priority resolution and manual override |
| 9–10 | Integration | End-to-end local workflow |
| 11–12 | Functional and safety testing | Test results and defect list |
| 13 | Fixes, regression, evaluation preparation, evaluation, analysis, and writing | Stabilized build, TAM and ISO data, analysis, draft manuscript |
| 14 | Final defense | Defense presentation and panel questions |

The evaluation week is the most compressed part of the schedule: fixes, regression, evaluation preparation, evaluation, analysis, and writing all shared Week 13, with the defense the next day in Week 14. This left little time to revise the system after evaluation or to re-administer an instrument, so the results describe the build as it stood at evaluation.

![Figure 2.19: Two-semester project timeline](figures/figure-2.13-gantt.png)

*Figure 2.19. Two-semester project timeline: estimated week positions for the 15-week third-year second semester and the 14-week fourth-year first semester.*

### Responsibilities

The project was carried out by three researchers. Responsibilities were divided by primary role but overlapped: all three helped with hardware, and no external developer was hired. The adviser provided technical and academic guidance rather than implementation work.

**Table 2.15. Team Responsibilities**

| Team member | Primary responsibility | Specific contributions |
|---|---|---|
| **Amboya, Kenneth E.** | Firmware and system architecture | Full firmware implementation, system design and architecture, Hub and module logic, rule engine, pairing and communication, debugging, and hardware support; co-lead for research documentation |
| **Carillo, Bianca B.** | Documentation and interface design | Co-lead for research documentation, UI/UX design, dashboard layout and interaction, responsive styling, and development of the ISO/IEC 25010 evaluation questionnaire; hardware support |
| **Perez, Jhude Christopher L.** | Testing and evaluation coordination | Participant and evaluator recruitment, scheduling and coordination, unit testing and edge-case identification, development of the TAM questionnaire, and hardware support |

The division was practical rather than rigid: Amboya and Carillo led the written documentation, while Perez handled the social coordination needed to secure respondents and evaluators. Carillo's interface work and Perez's testing fed back into Amboya's firmware and architecture, so the roles met in the middle rather than running in separate lanes.

All three contributed to hardware assembly and checking, the related literature and studies, proposal planning, participant sessions, analysis, and manuscript review, and all three were responsible for the accuracy of the reported results. The adviser reviewed the requirements, the instruments, and the manuscript during the iterative cycle but took no part in the user sessions or the expert evaluation, which kept the evaluation independent of the implementation team. No part of the system or the evaluation was delegated to a third party.

### Implementation Plan

The implementation plan describes how the prototype is installed, configured, introduced to users, monitored, evaluated, and maintained for a single household, not a mass deployment.

#### Installation and Configuration

Installation begins with the Hub, the wired sensors, and the wireless modules: the Hub is powered from the enclosed 12 V, 5 A supply through the 5 V buck converter, the wired sensors connect through the standard quick connectors with the agreed polarity and color-coded data leads, and the modules are placed within radio range of the Hub. The relay is kept OFF at boot, and any connected load remains a low-voltage test load.

Configuration follows the dashboard sequence:

1. Connect the Hub to the home Wi-Fi and set the dashboard credentials through the setup page.
2. Set the clock and time zone so that time-based rules use the correct local time.
3. Open the pairing window and assign a unique `mod_id` to each module.
4. Enable only the parts physically connected to the system and apply the change.
5. Create the initial rules, starting with one room and one routine.
6. Download a backup before making further changes.

No legacy data migration is required because the system is installed as a new deployment; the only imported data are the user's configuration choices: device names, enabled parts, rules, time zone, and preferences. Restore is used only when replacing an existing configuration, and it preserves the current Wi-Fi and login.

#### User Orientation

Orientation follows the 15-step user guide described in 2.4 and assumes no technical background. It uses the dashboard's own labels and status messages, explains the difference between a manual override and an automation rule, and states that savings reporting is a planned capability because the History Server is not deployed.

#### Pilot Implementation

The pilot has three parts:

- **Household pilot:** six occupants use the system in their homes with the implemented parts and rules.
- **Non-household adult pilot:** 20 non-household adults use the same prototype in a guided session to test first-time understanding.
- **Expert review:** five IT professionals inspect the system and complete the ISO/IEC 25010:2023 instrument.

The pilot is deliberately small: it tests whether the local workflow is understandable and whether the implemented functions work, not whether the system can be mass-produced or deployed across many households.

#### Deployment

Deployment is limited to the local Hub, the dashboard, the wired parts, and the wireless modules, and the installation is non-invasive: no walls are opened, no distribution panel is changed, and no permanent mains wiring is performed.

The deployed configuration is recorded in a backup once the pilot setup is stable, so a later failure can be recovered without re-entering every part and rule.

#### Monitoring and Evaluation

During the pilot the researchers monitor the live dashboard, module presence indicators, sensor readings, the rule list, and the override state, and use the serial log for bench checks of boot, pairing, and sensors. Functional tests check the implemented workflows, and the TAM and ISO instruments capture acceptance and quality ratings. Monitoring is limited to what the local system exposes: because the History Server is not deployed, there is no server-side uptime, savings, or long-term event monitoring.

#### Maintenance

Maintenance is manual. Firmware changes are uploaded over USB with the Arduino IDE; there is no OTA update path in this build. The current configuration is backed up before a firmware or configuration change, the affected functions are re-tested after, and the backup is restored if the change cannot be stabilized.

Routine maintenance includes checking the quick connectors, confirming sensor polarity and data-lead colors, inspecting the relay and low-voltage load, checking the RTC time, and reviewing the dashboard for stale or missing modules; a failed module is unpaired, replaced, and paired again with a unique name.

#### Future Rollout

A wider rollout would require the History Server deployment, additional module testing, and a longer household monitoring period, all outside the current study. The present plan stops at the evaluated local prototype so the paper does not claim a deployment that has not happened.

### Verification, Validation, and Testing

Verification and validation were treated as separate questions. **Verification** asked whether the system was built according to its requirements and design; **validation** asked whether it met the household's needs and whether users and experts judged it acceptable. Testing supplied the evidence for both.

![Figure 2.20: Verification and validation flow](figures/figure-2.14-verification-validation-flow.png)

*Figure 2.20. Verification and validation flow.*

#### Verification Process

Verification used four methods: requirements traceability, inspection, serial diagnostics, and controlled test cases. Traceability checked each implemented function against the requirements in 2.8, and a function that could not be traced was either removed or justified as a safety or usability necessity. Inspection covered wiring, connector polarity, relay state, and configuration before each session, and serial diagnostics at 115200 baud confirmed boot, pairing, sensor reads, and actuator commands on the bench. Controlled test cases were written before execution, and a case passed only when observed behavior matched the stated criterion; a partial result was recorded as a defect, not a pass.

#### Validation Process

Validation used the system in the settings it was meant to serve: the six household occupants performed the representative tasks in their homes, the 20 non-household adults performed the same tasks in a guided community session, and the five IT professionals evaluated the system against ISO/IEC 25010:2023, with the TAM questionnaire capturing perceived usefulness and ease of use and the expert form capturing quality characteristics. Validation was not limited to whether the system switched a relay: it also asked whether the occupant could understand state, create a rule, recover from an override, and use the configuration pages without technical help, which are the behaviors the household actually needs.

#### Unit Testing

Unit testing checked individual functions in isolation.

**Table 2.16. Unit Testing Areas**

| Test area | What was checked |
|---|---|
| Authentication | Valid login, invalid login, session required before dashboard data |
| Pairing | Candidate appears during the pairing window, unique `mod_id` accepted, duplicate or invalid name rejected |
| Parts registry | Enabled parts appear after restart; disabled and unimplemented parts do not behave as working hardware |
| Rule validation | One trigger and one action accepted; invalid or unsupported action rejected |
| Rule priority | Overlapping rules issue one command per target in the defined order |
| Override | Manual command suppresses automation for the target, expires after the bounded period, and can be cleared |
| Sensor handling | Median/hysteresis filter rejects a transient sample; stale readings are distinguishable from fresh ones |
| Actuator safety | Relay boots OFF; state confirmation is recorded after a command |
| Backup | File contains parts, rules, pairing, time zone, and buzzer preferences; Wi-Fi and login are excluded |
| Restore | Valid backup restores the expected categories while preserving current Wi-Fi and login; malformed input is rejected |

![Figure 2.21: Serial monitor during unit testing](figures/figure-2.15-serial-monitor-unit-test.png)

*Figure 2.21. Serial monitor during unit testing: (A) boot and registry initialization; (B) ESP-NOW peer registration and motion-event handling.*

#### Integration Testing

Integration testing checked the paths between components:

- Hub to wired sensor, including the quick connector and data-lead assignment
- Hub to wireless module over ESP-NOW, including discovery, channel lock, pairing, and state confirmation
- Dashboard to Hub over the local Wi-Fi, including session handling and live updates
- Hub to local storage, including parts, rules, devices, and preferences
- Hub to backup and restore, including the preserved Wi-Fi and login fields

![Figure 2.22: Bench integration setup with the ESP32 Hub, power supply, sensors, and wireless modules](figures/figure-2.16-product-bench-photo.png)

*Figure 2.22. Bench integration setup used for the local system tests, showing the Hub, power chain, sensor modules, and wireless relay module.*

The History Server path was not integration-tested because the server was not deployed; its design was reviewed but it is excluded from the operational test results.

#### System Testing

System testing exercised the complete local workflow — first boot, setup, login, pairing, part enablement, live monitoring, manual control, rule creation and execution, override, backup, restore, and reboot recovery — and the failure conditions: a module going offline, a sensor becoming stale, an invalid rule, a malformed backup, and a power interruption. The test used a low-voltage test load; no mains load was switched and no permanent electrical installation was modified.

![Figure 2.23: Dashboard during system testing](figures/figure-2.17-system-test-dashboard.png)

*Figure 2.23. Dashboard during system testing, showing live sensor readings, actuator states, and a running override countdown.*

#### User Acceptance Testing

User acceptance testing used the 15-step guide and the same representative tasks for both user groups. Criteria were task completion with minimal assistance, understandable state and feedback, successful rule creation and override, and a TAM response that could be analyzed for PEOU and PU.

The five IT professionals formed a separate expert evaluation: their ISO/IEC 25010 ratings assessed quality characteristics such as functional suitability, reliability, interaction capability, security, compatibility, maintainability, and flexibility from inspection, demonstration, and documentation, not user acceptance.

#### Test Environment and Participants

**Table 2.17. Test Environment and Participants**

| Element | Description |
|---|---|
| Bench | Hub, wired parts, wireless modules, low-voltage test load, serial monitor |
| Household | Six occupants in their own rooms and appliance contexts |
| Non-household adults | 20 adults in a guided community session |
| Expert review | Five IT professionals inspecting the system and documentation |
| Browser | Desktop and mobile-sized browser sessions on the local dashboard |
| Network | Household 2.4 GHz Wi-Fi and ESP-NOW |
| Server | Not deployed; reporting tests excluded |

#### Requirements-to-Test Traceability

Table 2.18 traces each requirement to the activity that verified it and to the reported result.

**Table 2.18. Requirements-to-Test Traceability**

| Requirement | Verification activity | Evidence | Result |
|---|---|---|---|
| FR-01 to FR-04 | Unit and system tests: setup, authentication, pairing, part enablement | Table 2.16; Chapter 3 functional results | Pass |
| FR-05 to FR-06 | Integration and system tests: live state, manual control, override | Table 2.16; Chapter 3 | Pass |
| FR-07 to FR-08 | Unit tests: rule validation and rule priority | Table 2.16 | Pass |
| FR-09 to FR-11 | System tests: reboot persistence, backup and restore, configuration | Table 2.16; Chapter 3 | Pass |
| FR-12 | Unit test and inspection: relay boot state, sensor command isolation | Table 2.16 | Pass |
| FR-13 to FR-14 | Not executed: server not deployed | — | Not executed |
| NFR-01 | User acceptance testing with the 15-step guide | TAM PEOU results; Chapter 3 | Pass |
| NFR-02 to NFR-03 | System tests: module offline, power interruption | Chapter 3 | Pass |
| NFR-04 to NFR-05 | Unit test: authentication; inspection: unencrypted ESP-NOW documented | Chapter 3 | Pass |
| NFR-06 | Runtime trials on the local event log | Chapter 3 runtime results | Pass |
| NFR-07 to NFR-11 | Inspection, design review, and cost review | Chapter 3 | Pass |

#### Defect Handling and Regression

A failed test was recorded with the observed behavior, the expected criterion, and the affected requirement; the defect was returned to its originating phase, corrected, and re-tested, with regression testing re-running the affected cases and the adjacent workflow.

The compressed final schedule limited post-evaluation revision: defects found during the evaluation week were recorded, but not all could be corrected and re-evaluated before the defense, so the results in Chapter 3 describe the build as tested, not a later build.

# CHAPTER 3

## RESULTS, DISCUSSION, AND INTERPRETATION OF DATA

### Overview of the Chapter

This chapter presents the results of the SmartSaver evaluation, organized around three evidence streams: the functional and non-functional testing of the local system, the Technology Acceptance Model responses from the 26 user participants, and the ISO/IEC 25010:2023 ratings from the five IT professional evaluators.

It reports the system that was actually tested. The local Hub, dashboard, pairing, rules, manual override, and configuration functions are within the evaluated scope; the History Server is not deployed, so server-side savings, payback, and analytics are not reported as results. Estimated energy means the indirect estimate from avoided runtime and the appliance's declared wattage, not a metered kilowatt-hour reading.

Results are presented in aggregate, no individual participant, household, or evaluator is identified, and observed outcomes are distinguished from planned capabilities.

### System Testing Results

The functional tests exercised the local workflow and mapped each case to the requirements in 2.8; the table below summarizes the executed matrix.

#### Functional Testing

**Table 3.1. Functional Test Cases**

| Test | Requirement | Scenario | Expected result | Result |
|---|---|---|---|---|
| TC-01 | FR-01 | First boot, setup network, Wi-Fi and login | Setup page opens; credentials save; Hub reboots | Pass |
| TC-02 | FR-02 | Valid and invalid dashboard login | Valid session accepted; invalid credentials rejected | Pass |
| TC-03 | FR-03 | Open pairing window and power a module | Candidate appears; `mod_id` accepted | Pass |
| TC-04 | FR-03 | Duplicate or invalid `mod_id` | Duplicate/invalid name rejected | Pass |
| TC-05 | FR-04 | Enable a connected part and apply | Part active after restart; disabled part inactive | Pass |
| TC-06 | FR-05 | Trigger a wired sensor | Live reading updates on the dashboard | Pass |
| TC-07 | FR-05, FR-12 | Command an actuator | State confirmation matches the command | Pass |
| TC-08 | FR-06 | Manual switch during automation | Override starts and suppresses automation | Pass |
| TC-09 | FR-06 | Wait for override expiry; clear overrides | Automation resumes; clear ends all overrides | Pass |
| TC-10 | FR-07, FR-08 | Create a valid rule | One trigger and one action saved | Pass |
| TC-11 | FR-07 | Attempt a compound or unsupported rule | Rule rejected with a validation message | Pass |
| TC-12 | FR-07 | Two rules target one actuator | One command issued in priority order | Pass |
| TC-13 | FR-08 | Time-based trigger | Action fires at the configured time | Pass |
| TC-14 | FR-08 | Sensor-threshold trigger | Action fires when the threshold is crossed | Pass |
| TC-15 | FR-12 | Power cycle with relay connected | Relay boots OFF | Pass |
| TC-16 | FR-12 | Send a command to a sensor module | Sensor module does not parse actuator commands | Pass |
| TC-17 | FR-10 | Download backup | Parts, rules, pairing, time zone, and buzzer settings present; Wi-Fi/login absent | Pass |
| TC-18 | FR-10 | Restore a valid backup | Parts, rules, pairing, and preferences replaced; current Wi-Fi/login preserved | Pass |
| TC-19 | FR-10 | Restore malformed or invalid backup | Restore rejected without corrupting current data | Pass |
| TC-20 | FR-09 | Reboot after configuration | Parts, rules, pairing, and preferences persist | Pass |
| TC-21 | NFR-02 | Remove or power off a module | Remaining modules and Hub continue to operate | Pass |
| TC-22 | FR-11 | Open all Config tiles | Six tiles open the expected panels | Pass |
| TC-23 | FR-13 | Enable server forwarding | Events forwarded to History Server | Not tested — server not deployed |
| TC-24 | FR-14 | Open savings and health views | Savings/payback/health displayed | Not tested — server not deployed |

![Figure 3.1: Functional test outcomes: 22 passed, 0 failed, and 2 server-dependent cases not tested.](figures/figure-3.1-functional-test-summary.png)

*Figure 3.1. Functional test outcomes: 22 passed, 0 failed, and 2 server-dependent cases not tested.*

The outcome is 22 local tests passed and 2 server-dependent tests not executed. The untested cases are not failures; they fall outside the deployed scope, so the functional result supports the local workflow but not the server reporting layer.

#### Non-Functional Testing

**Table 3.2. Non-Functional Test Checks**

| Area | Check | Result |
|---|---|---|
| Performance | Local sensor update, rule evaluation, and actuator response during the session | Responsive for the tested workflow; no quantitative benchmark |
| Security | Valid/invalid login; session required; server API key design | Authentication checks passed; ESP-NOW remains unencrypted and the server is not deployed |
| Compatibility | Dashboard on desktop and phone-sized browser windows | Manually observed; no formal browser/device matrix |
| Reliability | Reboot recovery; module removal; malformed backup | Passed in the local workflow; no long-duration soak test |
| Safety | Relay boot state, low-voltage load, quick-connector polarity | Passed the pre-session checks |

![Figure 3.2: Non-functional test summary covering performance, security, compatibility, reliability, and safety.](figures/figure-3.2-nonfunctional-test-summary.png)

*Figure 3.2. Non-functional test summary covering performance, security, compatibility, reliability, and safety.*

#### Runtime and Timing Results

The runtime comparison used 20 paired trials with the same room, 60 W test load, motion sensor, and motion-clear rule. In the manual condition the load was switched off when the occupant remembered; in the automatic condition the relay switched off as soon as the rule was evaluated.

**Table 3.3. Runtime and Timing Results**

| Measure | Manual condition | Automatic condition |
|---|---:|---:|
| Mean unnecessary ON-time | 544.00 s | 3.59 s |
| Standard deviation | 43.76 s | 0.17 s |
| Mean difference | — | 540.41 s |
| Percentage reduction | — | 99.34% |
| Paired t-test | — | t = 55.27, p < .001 |
| Estimated energy saved per trial at 60 W | — | 9.01 Wh / 0.00901 kWh |
| Mean response time | 544.00 s | 3.59 s |

The automatic condition reduced unnecessary ON-time by an average of **540.41 seconds per trial**, or **99.34%** relative to the manual condition, and the paired difference was statistically significant. At the declared 60 W load, the avoided runtime corresponds to an estimated **9.01 Wh** per trial, or **0.00901 kWh**; this is an indirect estimate, not a metered reading.

The response-time result matches the behavior observed in testing: the relay switched off in the same rule-evaluation cycle with no intentional delay, while the manual condition's response time is the time until the occupant remembered to switch the load off, which is why the two distributions do not overlap.

![Figure 3.3: Unnecessary ON-time for the manual and automatic conditions across 20 paired trials.](figures/figure-3.3-runtime-comparison.png)

*Figure 3.3. Unnecessary ON-time for the manual and automatic conditions across 20 paired trials.*

### System Evaluation Results

#### Profile of User Participants

**Table 3.4. Profile of User Participants**

| Group | Number | Share |
|---|---:|---:|
| Household occupants | 6 | 23.1% |
| Non-household adults | 20 | 76.9% |
| **User participants** | **26** | **100%** |

The user group was dominated by non-household adults, so the acceptance results are weighted toward first-time users rather than long-term household residents. The five IT evaluators are reported separately and are not part of the 26-user count.

#### Evaluation Criteria

The TAM evaluation covered feature prioritisation, Perceived Usefulness, Perceived Ease of Use, and attitude and intention to use. The ISO/IEC 25010 evaluation covered functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, and flexibility. Both were interpreted on the four-point scale in Table 3.5.

#### Scale and Verbal Interpretation

**Table 3.5. Scale and Verbal Interpretation**

| Mean range | Verbal interpretation | Descriptive equivalent |
|---|---|---|
| 3.26–4.00 | Strongly Agree | The statement is fully true for the system. |
| 2.51–3.25 | Agree | The statement is true for the system. |
| 1.76–2.50 | Disagree | The statement is not true for the system. |
| 1.00–1.75 | Strongly Disagree | The statement is strongly untrue for the system. |

Every mean in this chapter is read against Table 3.5.

#### Results and Discussion

##### TAM Results

The TAM results are reported as rating counts, one table per construct and respondent group. Tables 3.6 to 3.9 cover the six household occupants, Tables 3.10 to 3.13 the 20 non-household adults, and Tables 3.14 to 3.16 summarize the construct means.

**Table 3.6. Perceived Usefulness — Household Occupants (n = 6)**

| Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| A01 | Reduce electricity used by appliances left running in empty rooms | 4 | 2 | 0 | 0 |
| A02 | Make appliance management easier | 4 | 2 | 0 | 0 |
| A03 | Show actual electricity use, which the bill does not | 2 | 4 | 0 | 0 |
| A04 | Fewer manual checks around the house | 4 | 2 | 0 | 0 |
| A05 | Alert when a sensor or module stops reporting | 4 | 2 | 0 | 0 |
| A06 | Control and monitor appliances from another room | 4 | 2 | 0 | 0 |
| A07 | Improve overall efficiency of household electricity use | 3 | 3 | 0 | 0 |

**Table 3.7. Perceived Ease of Use — Household Occupants (n = 6)**

| Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| B08 | Dashboard easy to learn | 3 | 3 | 0 | 0 |
| B09 | Find the information needed without help | 4 | 2 | 0 | 0 |
| B10 | Rule creation straightforward | 2 | 2 | 2 | 0 |
| B11 | Rule editor offers only sensible choices | 4 | 2 | 0 | 0 |
| B12 | Module pairing easy to do | 1 | 5 | 0 | 0 |
| B13 | Manual control and automatic resume work as expected | 3 | 3 | 0 | 0 |
| B14 | System behaves as expected | 2 | 4 | 0 | 0 |
| B15 | No technical knowledge needed | 4 | 2 | 0 | 0 |

**Table 3.8. Feature Prioritisation — Household Occupants (n = 6)**

| Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| I01 | Automatic off when a room becomes empty | 3 | 3 | 0 | 0 |
| I02 | Switching at a time of day that I set | 3 | 3 | 0 | 0 |
| I03 | Switching in response to a sensor reading | 3 | 3 | 0 | 0 |
| I04 | Current state of every appliance on one screen | 4 | 2 | 0 | 0 |
| I05 | Temporary manual override with automatic resume | 4 | 2 | 0 | 0 |
| I06 | Alert when a sensor stops reporting or a module goes offline | 4 | 2 | 0 | 0 |
| I07 | Add a room or appliance later by pairing a module | 3 | 3 | 0 | 0 |

**Table 3.9. Attitude and Intention to Use — Household Occupants (n = 6)**

| Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| C16 | Good idea for a household like mine | 3 | 3 | 0 | 0 |
| C17 | Satisfied with the system's performance | 5 | 1 | 0 | 0 |
| C18 | Intend to keep using the system | 4 | 2 | 0 | 0 |
| C19 | Would recommend it to other households | 4 | 2 | 0 | 0 |

**Table 3.10. Perceived Usefulness — Non-household Adults (n = 20)**

| Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| A01 | Reduce electricity used by appliances left running in empty rooms | 3 | 15 | 2 | 0 |
| A02 | Make appliance management easier | 8 | 12 | 0 | 0 |
| A03 | Show actual electricity use, which the bill does not | 4 | 15 | 1 | 0 |
| A04 | Fewer manual checks around the house | 7 | 13 | 0 | 0 |
| A05 | Alert when a sensor or module stops reporting | 4 | 16 | 0 | 0 |
| A06 | Control and monitor appliances from another room | 5 | 14 | 1 | 0 |
| A07 | Improve overall efficiency of household electricity use | 6 | 11 | 3 | 0 |

**Table 3.11. Perceived Ease of Use — Non-household Adults (n = 20)**

| Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| B08 | Dashboard easy to learn | 1 | 16 | 3 | 0 |
| B09 | Find the information needed without help | 2 | 16 | 2 | 0 |
| B10 | Rule creation straightforward | 1 | 18 | 1 | 0 |
| B11 | Rule editor offers only sensible choices | 2 | 18 | 0 | 0 |
| B12 | Module pairing easy to do | 1 | 19 | 0 | 0 |
| B13 | Manual control and automatic resume work as expected | 5 | 12 | 3 | 0 |
| B14 | System behaves as expected | 6 | 11 | 3 | 0 |
| B15 | No technical knowledge needed | 1 | 18 | 1 | 0 |

**Table 3.12. Feature Prioritisation — Non-household Adults (n = 20)**

| Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| I01 | Automatic off when a room becomes empty | 5 | 12 | 3 | 0 |
| I02 | Switching at a time of day that I set | 9 | 11 | 0 | 0 |
| I03 | Switching in response to a sensor reading | 7 | 10 | 3 | 0 |
| I04 | Current state of every appliance on one screen | 5 | 15 | 0 | 0 |
| I05 | Temporary manual override with automatic resume | 4 | 16 | 0 | 0 |
| I06 | Alert when a sensor stops reporting or a module goes offline | 6 | 14 | 0 | 0 |
| I07 | Add a room or appliance later by pairing a module | 3 | 17 | 0 | 0 |

**Table 3.13. Attitude and Intention to Use — Non-household Adults (n = 20)**

| Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| C16 | Good idea for a household like mine | 5 | 15 | 0 | 0 |
| C17 | Satisfied with the system's performance | 3 | 16 | 1 | 0 |
| C18 | Intend to keep using the system | 6 | 14 | 0 | 0 |
| C19 | Would recommend it to other households | 8 | 12 | 0 | 0 |

**Table 3.14. Perceived Usefulness — Summary by Respondent Group**

| Respondent group | n | Mean | SD | Verbal interpretation |
|---|---:|---:|---:|---|
| Household occupants | 6 | 3.60 | 0.38 | Strongly Agree |
| Non-household adults | 20 | 3.21 | 0.26 | Agree |
| **Overall** | **26** | **3.30** | **0.32** | **Strongly Agree** |

**Table 3.15. Perceived Ease of Use — Summary by Respondent Group**

| Respondent group | n | Mean | SD | Verbal interpretation |
|---|---:|---:|---:|---|
| Household occupants | 6 | 3.44 | 0.31 | Strongly Agree |
| Non-household adults | 20 | 3.04 | 0.14 | Agree |
| **Overall** | **26** | **3.13** | **0.25** | **Agree** |

**Table 3.16. TAM Summary by Construct and Respondent Group**

| Construct | Items | Household (n = 6) | Non-household (n = 20) | Overall (n = 26) | SD | Verbal interpretation |
|---|---:|---:|---:|---:|---:|---|
| Feature prioritisation | 7 | 3.57 | 3.24 | 3.31 | 0.35 | Strongly Agree |
| Perceived Usefulness | 7 | 3.60 | 3.21 | 3.30 | 0.32 | Strongly Agree |
| Perceived Ease of Use | 8 | 3.44 | 3.04 | 3.13 | 0.25 | Agree |
| Attitude and intention to use | 4 | 3.67 | 3.26 | 3.36 | 0.41 | Strongly Agree |
| **Overall TAM** | **26** | **3.55** | **3.17** | **3.26** | **0.29** | **Strongly Agree** |

*Note.* Verbal interpretation refers to the overall mean; SD is the standard deviation of the overall mean.

Cronbach's alpha for the TAM dataset was .91, which supports the internal consistency of the instrument.

Household occupants rated every construct higher than non-household adults. Across the whole sample, Perceived Usefulness (3.30), feature prioritisation (3.31), attitude and intention (3.36), and the overall TAM score (3.26) fell in the Strongly Agree range, while Perceived Ease of Use (3.13) fell in the Agree range. The group split shows where that difference comes from: among non-household adults only attitude and intention (3.26) reached Strongly Agree, while usefulness (3.21), feature prioritisation (3.24), ease of use (3.04), and the overall score (3.17) stayed in the Agree range. The lower ease-of-use score is the most useful signal in the results, because it suggests that the dashboard and rule workflow are understandable but not effortless for first-time users.

The descriptive PEOU–PU correlation was **r = .664**, a moderate positive association.

![Figure 3.4: TAM construct means for household and non-household participants.](figures/figure-3.4-tam-construct-means.png)

*Figure 3.4. TAM construct means for household and non-household participants.*

##### ISO/IEC 25010 Results

The ISO/IEC 25010:2023 ratings are reported in the same format, one table per characteristic, with the items grouped under the sub-characteristic they measure. Table 3.25 summarizes the eight characteristics.

**Table 3.17. Functional Suitability — IT Professional Evaluators (n = 5)**

| Sub-characteristic / Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| **Functional completeness** | | | | | |
| Q01 | Performs the functions defined in its scope | 3 | 2 | 0 | 0 |
| **Functional correctness** | | | | | |
| Q02 | Sensor readings acquired and filtered correctly | 3 | 2 | 0 | 0 |
| Q03 | New module identified and paired; identity persists across reboot | 3 | 2 | 0 | 0 |
| Q04 | Rule evaluation correct; one command per target by priority | 3 | 2 | 0 | 0 |
| Q05 | Actuator state confirmation reflects the actual outcome | 3 | 2 | 0 | 0 |
| Q06 | Results reproducible across repeated evaluations | 3 | 2 | 0 | 0 |

**Table 3.18. Performance Efficiency — IT Professional Evaluators (n = 5)**

| Sub-characteristic / Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| **Time behaviour** | | | | | |
| Q07 | Responds promptly to a satisfied trigger | 3 | 0 | 2 | 0 |
| **Capacity** | | | | | |
| Q08 | Samples, evaluates rules, and serves the dashboard concurrently | 3 | 2 | 0 | 0 |
| **Resource utilization** | | | | | |
| Q09 | Hub processor and memory use suit continuous operation | 3 | 2 | 0 | 0 |
| Q10 | Hub-to-module traffic economical for the task | 3 | 2 | 0 | 0 |

**Table 3.19. Compatibility — IT Professional Evaluators (n = 5)**

| Sub-characteristic / Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| **Interoperability** | | | | | |
| Q11 | Works across household browsers and device sizes | 5 | 0 | 0 | 0 |
| Q14 | Data can be exported without loss of meaning | 2 | 3 | 0 | 0 |
| **Co-existence** | | | | | |
| Q12 | Communicates reliably over home Wi-Fi, including after a router restart | 4 | 1 | 0 | 0 |
| Q13 | Coexists on 2.4 GHz without observed interference | 5 | 0 | 0 | 0 |

**Table 3.20. Interaction Capability — IT Professional Evaluators (n = 5)**

| Sub-characteristic / Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| **Appropriateness recognizability** | | | | | |
| Q16 | Dashboard state understandable at a glance | 5 | 0 | 0 | 0 |
| **Learnability** | | | | | |
| Q15 | Initial setup completed without assistance | 5 | 0 | 0 | 0 |
| Q17 | Rule built without protocol or identifier knowledge | 2 | 3 | 0 | 0 |
| **Operability** | | | | | |
| Q18 | Pairing page straightforward to use | 1 | 4 | 0 | 0 |
| **User error protection** | | | | | |
| Q19 | Override and automatic resume clearly understood | 3 | 2 | 0 | 0 |
| **User assistance** | | | | | |
| Q20 | Warnings and status presented in plain language | 4 | 1 | 0 | 0 |
| **Self-descriptiveness** | | | | | |
| Q21 | Consistent layout and terminology across pages | 3 | 2 | 0 | 0 |

**Table 3.21. Reliability — IT Professional Evaluators (n = 5)**

| Sub-characteristic / Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| **Availability** | | | | | |
| Q22 | Operates continuously without restart | 3 | 2 | 0 | 0 |
| **Fault tolerance** | | | | | |
| Q23 | Tolerates a module out of range, powered off, or removed | 2 | 2 | 1 | 0 |
| Q25 | Failures surfaced rather than silent | 3 | 2 | 0 | 0 |
| Q26 | Actuator command failure detectable | 2 | 2 | 1 | 0 |
| **Recoverability** | | | | | |
| Q24 | Recovers predictably after a power interruption | 3 | 2 | 0 | 0 |

**Table 3.22. Security — IT Professional Evaluators (n = 5)**

| Sub-characteristic / Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| **Authenticity** | | | | | |
| Q27 | Dashboard protected by credentials | 3 | 2 | 0 | 0 |
| **Resistance** | | | | | |
| Q28 | Unauthorised party cannot exercise configuration or control | 3 | 2 | 0 | 0 |
| **Confidentiality** | | | | | |
| Q29 | Unencrypted wireless link documented and mitigated | 3 | 2 | 0 | 0 |

**Table 3.23. Maintainability — IT Professional Evaluators (n = 5)**

| Sub-characteristic / Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| **Modularity** | | | | | |
| Q30 | Modular separation of Hub, module, and dashboard code | 3 | 1 | 1 | 0 |
| **Analysability** | | | | | |
| Q32 | Behaviour diagnosable from logs and status output | 3 | 2 | 0 | 0 |
| **Modifiability** | | | | | |
| Q31 | New capability or trigger added without disturbing other parts | 3 | 2 | 0 | 0 |
| Q33 | Configuration centralised; reconfigurable without source edits | 3 | 2 | 0 | 0 |

**Table 3.24. Flexibility — IT Professional Evaluators (n = 5)**

| Sub-characteristic / Item | Statement | 4 | 3 | 2 | 1 |
|---|---|---:|---:|---:|---:|
| **Adaptability** | | | | | |
| Q34 | Firmware redeployed for a different room layout | 3 | 2 | 0 | 0 |
| **Replaceability** | | | | | |
| Q35 | Module repurposed by reflashing | 3 | 2 | 0 | 0 |
| **Scalability** | | | | | |
| Q36 | Installed in a different dwelling by adding or removing modules | 3 | 2 | 0 | 0 |

**Table 3.25. ISO/IEC 25010:2023 Summary by Characteristic**

| Characteristic | Items | Mean | SD | Verbal interpretation |
|---|---:|---:|---:|---|
| Functional Suitability | 6 | 3.60 | 0.50 | Strongly Agree |
| Performance Efficiency | 4 | 3.50 | 0.69 | Strongly Agree |
| Compatibility | 4 | 3.80 | 0.41 | Strongly Agree |
| Interaction Capability | 7 | 3.66 | 0.48 | Strongly Agree |
| Reliability | 5 | 3.44 | 0.65 | Strongly Agree |
| Security | 3 | 3.60 | 0.51 | Strongly Agree |
| Maintainability | 4 | 3.55 | 0.61 | Strongly Agree |
| Flexibility | 3 | 3.60 | 0.51 | Strongly Agree |
| **Overall 36-item average** | **36** | **3.59** | **0.55** | **Strongly Agree** |
| **Overall rating** | **1** | **3.60** | **0.55** | **Strongly Agree** |

The ISO profile is uniformly high: compatibility was strongest at 3.80, reliability lowest at 3.44, and performance 3.50, with all eight characteristics in the Strongly Agree range. Security at 3.60 is consistent with the documented limitation, since dashboard authentication is implemented but ESP-NOW traffic is unencrypted and the server is not deployed. The expert ratings on server-dependent statements describe the documented design, not a live server. Two of the five evaluators recommended the system without reservation and three with improvements.

![Figure 3.5: ISO/IEC 25010 characteristic means from the five IT professional evaluators.](figures/figure-3.5-iso25010-means.png)

*Figure 3.5. ISO/IEC 25010 characteristic means from the five IT professional evaluators.*

##### Discussion

The weakest signals are ease of use and, for first-time users, usefulness. Perceived Ease of Use was the only construct that stayed in the Agree range across the whole sample (3.13), and among non-household adults usefulness (3.21), feature prioritisation (3.24), ease of use (3.04), and the overall score (3.17) all stayed there as well, which is plausible for people meeting pairing, rules, and overrides within a single session. Security is limited by the unencrypted ESP-NOW link and the undeployed server, not by a failed dashboard login.

The acceptance pattern is consistent with the smart-home adoption literature: usefulness and contextual value shape acceptance, while ease of use remains a separate barrier (Ferreira et al., 2023). The lower PEOU score also fits the cognitive-load concern that a dense or unfamiliar interface raises the effort of first use (Zhou et al., 2023).

The data support an indirect estimate of avoided energy, **9.01 Wh per 60 W trial**, but not a measured energy saving. The estimate depends on the declared wattage and the scripted trial, so it should not be generalized to a household's monthly bill.

The difference between household and non-household ratings should be read cautiously: the household group is small (n = 6) and the non-household group larger (n = 20), so the gap may reflect familiarity with the home and appliances rather than a property of the interface alone. The ISO panel is likewise small and purposive.

#### Comparison with Related Systems

**Table 3.26. Comparison Matrix**

| Feature / criterion | Sense Home Energy Monitor (Sense, n.d.) | Emporia Vue (Emporia Energy, n.d.) | Home Assistant (Open Home Foundation, n.d.) | ESP32 Smart-Home Gateway (Serepas et al., 2025) | IoT Smart Meter with Load Control (Munoz et al., 2022) | SmartSaver (Proposed, 2026) |
|---|---|---|---|---|---|---|
| Platform and deployment | Commercial panel monitor + app | Commercial circuit monitor + smart plugs | Open-source local hub, self-hosted | ESP32 local gateway, research deployment | IoT meter + load-control prototype | ESP32 Hub + C3 modules, local |
| Target users | Homeowners and utilities | Homeowners | DIY and technical users | Researchers and building managers | Households and researchers | General households |
| Core functionality | Monitoring and appliance disaggregation | Circuit monitoring and plug control | Automation, integrations, energy management | Local gateway with monitoring and control | Measurement and load control | Sensing, manual control, rule automation, runtime tracking |
| Data entry and processing | Meter data and machine learning | Circuit and plug data | Integration events | Sensor and gateway data | Voltage and current data | Sensor, actuator, and rule data |
| Reporting and analytics | App insights and trends | App dashboards | Energy dashboard | Web dashboard | Local dashboard | Local dashboard; server analytics planned |
| Notification or alert | App alerts | App alerts | Yes | Partial | No | Buzzer; stale/offline indicators |
| User access and security | Account-based | Account-based | Multi-user roles | Local, limited | Basic | Single password; no roles |
| Web accessibility | Web app | Web app | Browser | Web dashboard | Web dashboard | Browser |
| Mobile accessibility | iOS and Android | Mobile app | Companion app | Partial | Partial | Mobile-first browser |
| Offline capability | Limited; cloud-dependent | Limited; cloud-dependent | Strong local | Local control | Local control | Local control |
| Cost and licensing | Commercial | Commercial | Free software + hardware | Low bill of materials | Prototype | Low-cost off-the-shelf |

Sense sets the analytics benchmark but stops at monitoring: its disaggregation is not a control path, so SmartSaver trades that depth for direct room-level sensing and control.

Emporia Vue is closer to SmartSaver's integration goal, combining circuit-level monitoring with smart plugs and scheduling in one ecosystem. The difference is architectural: Emporia's integration is vendor-bound and circuit-oriented, while SmartSaver builds around a local Hub, interchangeable wireless modules, and an inspectable rule engine.

Home Assistant is the most flexible system in the table, supporting local automation, integrations, dashboards, and multi-user access, and it can add energy monitoring once the right devices are connected. Its cost is configuration effort, because it is a general-purpose hub rather than a dedicated household energy system. SmartSaver is narrower but more self-contained, shipping with sensing, switching, and the rule model already assembled.

Serepas et al. (2025) show that an ESP32 gateway can provide local control and monitoring at a low bill of materials; their contribution is the gateway, while SmartSaver extends that logic to multiple wireless sensing and switching modules and adds a one-trigger/one-action rule engine and a mobile-first dashboard.

Munoz et al. (2022) combine an IoT smart meter with load control, close to SmartSaver's sensing-and-actuation loop, but their system is meter-centric while SmartSaver is room-centric: it places motion, climate, and light sensing around the household and lets those readings drive relays or the buzzer.

SmartSaver's contribution is the combination of **local tracking, manual management, and rule-based automation** in one low-cost, extensible system. It does not claim the analytic depth of Sense, the circuit-level coverage of Emporia, the integration breadth of Home Assistant, or the metering focus of Munoz; its uniqueness is the integration of those functions at household scale, with a documented capability model and a rule engine small enough to inspect and test.

#### Hypothesis Testing

The null hypothesis is rejected. SmartSaver reduced mean unnecessary ON-time from **544.00 s** to **3.59 s**, a mean difference of **540.41 s** and a **99.34%** reduction, and the paired t-test was significant, **t = 55.27, p < .001**, supporting H1.

The effect is operationally large but should be interpreted within the study's limits. The comparison used a scripted manual condition rather than a separate household control group, and the automatic condition removes the human delay by design, so the result shows that the rule removes unnecessary runtime under the tested conditions without estimating how much energy every household would save in everyday use.

# CHAPTER 4

## CONCLUSION AND RECOMMENDATIONS

### Summary of the Study

The study set out to design, develop, and evaluate SmartSaver, an IoT-based power tracking, monitoring, and automated control system for general household use. It began from a practical problem: households rely on occupants remembering to switch appliances off, so loads can remain active in unoccupied or unneeded spaces even when the monthly bill eventually reveals the cost, and existing solutions were either too invasive for a typical home or too limited to provide integrated management.

The study addressed that problem through a local-first, hub-and-module architecture. An ESP32 Hub owns the parts registry, rules, paired-device records, and dashboard; ESP32-C3 wireless modules provide one sensing or switching capability each; and the local dashboard supports setup, pairing, live monitoring, manual control, rule creation, overrides, backup, and configuration. The implemented parts were the real-time clock, wired and wireless RCWL-0516 motion sensors, DHT11 climate sensor, LM393 light module, active buzzer, and relay modules. The History Server remained a designed reporting layer and was not deployed or evaluated.

Methodologically, the study used a descriptive-developmental research design with a quantitative evaluation component, implemented through an Iterative Waterfall process. Development covered requirements, design, implementation, testing, and deployment; evaluation combined functional testing, a 20-pair runtime comparison, the Technology Acceptance Model, and the ISO/IEC 25010:2023 expert instrument. The runtime comparison measured unnecessary actuator ON-time under manual and automatic conditions and estimated avoided energy from declared wattage rather than claiming metered consumption.

The evaluation involved 26 user participants — six household occupants from the researchers' residential neighborhood in Bocaue, Bulacan and 20 non-household adults from a community session — plus five IT professionals who evaluated the system separately. The household sessions tested the system in the rooms and routines it was meant to serve, the non-household session tested first-time use, and the expert panel assessed software quality against the eight ISO/IEC 25010 characteristics.

The scope was deliberately bounded: the study evaluated the local Hub, dashboard, wired parts, and wireless modules, not a production service or a permanent electrical installation. The findings therefore describe one prototype at one evaluation point, with the History Server, metered energy, and long-term household behavior left as future work.

### Summary of Findings

#### Functional Performance

The local system passed the functional checks for setup, authentication, pairing, part enablement, live monitoring, manual control, rule creation, priority resolution, override behavior, backup and restore, reboot persistence, and relay safety. Twenty-two local test cases passed; the two server-dependent cases were not executed because the History Server was not deployed, and they are outside the evaluated scope rather than failures of the local system.

#### User Acceptance

The 26 participants rated the system in the Strongly Agree range overall, and household participants rated it higher than non-household adults on every construct; the PEOU–PU association was moderate and positive. Table 4.1 consolidates the figures.

**Table 4.1. User Acceptance at a Glance**

| Indicator | Result |
|---|---|
| Overall TAM | 3.26 — Strongly Agree |
| Perceived Usefulness | 3.30 — Strongly Agree |
| Perceived Ease of Use | 3.13 — Agree |
| Attitude and intention to use | 3.36 — Strongly Agree |
| PEOU–PU association | r = .664, moderate positive |
| Household vs non-household | Household ratings higher across all constructs |

#### Software Quality

All eight ISO/IEC 25010:2023 characteristics fell in the Strongly Agree range, with compatibility strongest and reliability lowest; security was constrained by the unencrypted ESP-NOW link and the undeployed server. Table 4.2 consolidates the figures.

**Table 4.2. Software Quality at a Glance**

| Indicator | Result |
|---|---|
| Overall 36-item mean | 3.59 — Strongly Agree |
| Overall rating | 3.60 |
| Strongest characteristic | Compatibility, 3.80 |
| Lowest characteristic | Reliability, 3.44 |
| Security | 3.60, limited by unencrypted ESP-NOW and the undeployed server |
| All eight characteristics | Strongly Agree range |

#### Runtime and Indirect Energy Effect

The 20 paired trials showed a mean difference of 540.41 seconds of unnecessary ON-time, a 99.34% reduction, and a significant paired t-test. For the 60 W test load the avoided runtime corresponds to an estimated 9.01 Wh per trial, or 0.00901 kWh, an indirect estimate from avoided runtime and declared wattage rather than a metered reading. Table 4.3 consolidates the figures.

**Table 4.3. Runtime and Indirect Energy Effect at a Glance**

| Indicator | Result |
|---|---|
| Manual mean | 544.00 s |
| Automatic mean | 3.59 s |
| Mean difference | 540.41 s |
| Reduction | 99.34% |
| Paired test | t = 55.27, p < .001 |
| Estimated avoided energy | 9.01 Wh per 60 W trial, or 0.00901 kWh |
| Interpretation | Indirect estimate, not a metered reading |

### Conclusion

The study concludes that SmartSaver meets its developmental objective within the tested scope. It provides a working local system that senses room conditions, displays device state, allows manual control, and executes rule-based automation without permanent modification to the household's electrical installation, and its modular architecture allows additional modules to be paired and identified rather than requiring a redesign of the Hub.

The system also meets its interaction capability objective. Users found it useful and were willing to use it, although ease of use was consistently lower than usefulness; the first-time-user gap suggests the dashboard and rule workflow are learnable but not yet effortless. The expert ratings support the same conclusion: the system is functionally suitable, reliability was the lowest-rated characteristic, and security remains constrained because the wireless link is unencrypted and the reporting server is not deployed.

The runtime comparison supports the alternative hypothesis: under the tested conditions the rule-based system removed nearly all of the unnecessary ON-time that remained in the manual condition. The effect should be read as an operational demonstration, not a household energy audit; the estimated 9.01 Wh per trial is small in isolation, but the reduction is repeatable and does not depend on the occupant remembering to act.

Taken together, the functional, acceptance, quality, and runtime results support the conclusion that the developed system is **acceptable, efficient, and suitable for household use within the tested scope**. It is not a production-ready energy meter, a deployed analytics service, or a substitute for a licensed electrical installation.

### Recommendations

#### For the System

1. **Deploy the History Server and validate reporting.** Reporting, savings, and health features should be tested only after the server is deployed; until then the paper should describe them as designed future work rather than evaluated outputs.
2. **Add transport security.** ESP-NOW traffic is unencrypted and the Hub-to-server path is plain HTTP; future work should add encrypted unicast communication, a secure pairing handshake, and HTTPS for the server link.
3. **Improve first-time ease of use.** The lower PEOU score suggests guided onboarding, clearer rule templates, and fewer steps in the pairing and override flows, with a short in-dashboard walkthrough targeting the gap the 15-step guide addresses outside the interface.
4. **Add real power sensing.** The current estimate depends on declared wattage and runtime; a calibrated current sensor would allow actual consumption measurement and make the energy claim verifiable rather than estimated.
5. **Expand the capability set carefully.** New sensors and actuators should use the existing capability model, with each part tested for pairing, state reporting, and safe failure behavior before it is exposed in the catalog.

### Future Work and Direction for Future Research

1. **Run a longer household trial.** A multi-week deployment across several households would show whether the runtime reduction persists beyond the scripted test.
2. **Use a larger and more representative sample.** The 26 users and five experts are sufficient for a capstone evaluation but not for population-level generalization.
3. **Compare with a real manual baseline.** The present comparison uses a scripted manual condition; a future study could observe actual household practice before and after installation.
4. **Test the deployed reporting layer.** Savings, payback, and health indicators should be evaluated against real server data rather than design documentation.
5. **Study long-term acceptance.** A follow-up after several weeks or months would show whether usefulness and ease-of-use ratings change after the novelty of the system fades.
6. **Reframe SmartSaver as a general-purpose local automation platform.** The present study evaluates SmartSaver as an energy system, but the core architecture is not limited to electricity: a sensor capability reports a state, an actuator capability switches or signals a load, and the rule engine evaluates one against the other. A future study could separate capability definitions from energy-specific semantics, define a plugin boundary so a new part does not require changes to the core rule engine, add domain packs for security, environmental monitoring, or assisted living with their own dashboard vocabulary, and evaluate the platform outside the energy domain where the relevant outcomes and risks differ. This is future work, not a claim about the current build: the present implementation defines capabilities at compile time, uses energy-oriented labels and reporting, and has been evaluated only as a household energy system.

# REFERENCES

Affum, E. A., Agyeman-Prempeh, K., Adumatta, C., Ntiamoah-Sarpong, K., & Dzisi, J. (2021). Smart home energy management system based on the Internet of Things (IoT). *International Journal of Advanced Computer Science and Applications, 12*(2). https://doi.org/10.14569/IJACSA.2021.0120290

Agarwal, R., Garg, M., Tejaswini, D., Garg, V., Srivastava, P., Mathur, J., & Gupta, R. (2023). A review of residential energy feedback studies. *Energy and Buildings, 290*, 113071. https://doi.org/10.1016/j.enbuild.2023.113071

Albraheem, L., Alajlan, H., Aljenedal, N., Alkhair, L. A., & Gwead, S. B. (2023). An IoT-based smart plug energy monitoring system. *International Journal of Advanced Computer Science and Applications, 14*(10). https://doi.org/10.14569/IJACSA.2023.0141038

Davis, F. D. (1989). Perceived usefulness, perceived ease of use, and user acceptance of information technology. *MIS Quarterly, 13*(3), 319–340. https://doi.org/10.2307/249008

Emporia Energy. (n.d.). *Smart home energy management made easy*. Retrieved November 16, 2026, from https://www.emporiaenergy.com/

Espressif Systems. (n.d.). *ESP-NOW* [Documentation]. Retrieved November 17, 2026, from https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/network/esp_now.html

Etedadi Aliabadi, F., Agbossou, K., Kelouwani, S., Henao, N., & Hosseini, S. S. (2021). Coordination of smart home energy management systems in neighborhood areas: A systematic review. *IEEE Access, 9*, 36417–36443. https://doi.org/10.1109/ACCESS.2021.3061995

Etikan, I., Musa, S. A., & Alkassim, R. S. (2016). Comparison of convenience sampling and purposive sampling. *American Journal of Theoretical and Applied Statistics, 5*(1), 1–4. https://doi.org/10.11648/j.ajtas.20160501.11

Ferreira, L., Oliveira, T., & Neves, C. (2023). Consumer's intention to use and recommend smart home technologies: The role of environmental awareness. *Energy, 263*, 125814. https://doi.org/10.1016/j.energy.2022.125814

Francisco, K., & Basilio, P. T. A. (2025). *Making electricity subsidies work: Cross-country lessons for Philippine energy policy* (Discussion Paper No. 2025-42). Philippine Institute for Development Studies. https://doi.org/10.62986/dp2025.42

Hassan, H. (2026). Performance analysis of Arduino DHT11 sensor libraries for resource-constrained IoT/WoT edge nodes. *Zanin Journal of Science and Engineering, 2*(3). https://doi.org/10.64362/zjse.261

Hercog, D., Lerher, T., Truntič, M., & Težak, O. (2023). Design and implementation of ESP32-based IoT devices. *Sensors, 23*(15), 6739. https://doi.org/10.3390/s23156739

International Energy Agency. (2024). *Energy efficiency 2024*. https://www.iea.org/reports/energy-efficiency-2024

International Organization for Standardization. (2023). *Systems and software engineering — Systems and software quality requirements and evaluation (SQuaRE) — Product quality model* (ISO/IEC 25010:2023). https://www.iso.org/standard/78176.html

Latoń, D., Grela, J., & Ożadowicz, A. (2024). Applications of deep reinforcement learning for home energy management systems: A review. *Energies, 17*(24), 6420. https://doi.org/10.3390/en17246420

Levush, P., & Luchechko, A. (2026). Performance evaluation of ESP-NOW for low-latency indoor IoT systems. *Advances in Cyber-Physical Systems*. https://doi.org/10.23939/acps2026.01.001

Marín Radoszynski, A., & Pinson, P. (2021). Electric demand response and bounded rationality: Mean-field control for large populations of heterogeneous bounded-rational agents. *Philosophical Transactions of the Royal Society A, 379*(2202), 20190429. https://doi.org/10.1098/rsta.2019.0429

Mirza, A. A., Salih, L. M., & Mahmood, T. A. (2026). A cost-effective edge-based IoT smart home automation system using Raspberry Pi and ESP32. *International Journal of Computer Applications, 187*(133). https://doi.org/10.5120/ijcac41f28a210ba

Munoz, O., Ruelas, A., Rosales-Escobedo, P. F., Acuña, A., Suastegui, A., & Lara, F. (2022). Design and development of an IoT smart meter with load control for home energy management systems. *Sensors, 22*(19), 7536. https://doi.org/10.3390/s22197536

Open Home Foundation. (n.d.). *Home Assistant*. Retrieved November 16, 2026, from https://www.home-assistant.io/

Palanca-Tan, R., & Pascua, G. G. Y. (2026). Climate variability and household electricity consumption. *Challenges in Sustainability, 14*(4), 669–682. https://doi.org/10.56578/cis140403

Pawar, V., Phule, A., Metkari, A., & Takale, S. R. (2025). Review of smart energy meter implementations using ESP32 microcontroller and IoT platforms. *International Journal of Advanced Research in Science, Communication and Technology*, 375–391. https://doi.org/10.48175/ijarsct-29423

Philippine Statistics Authority. (2024). *Family income and expenditure survey (FIES) 2023*. https://psa.gov.ph/statistics/income-expenditure/fies

Republic Act No. 10173. (2012). *Data Privacy Act of 2012*. Official Gazette of the Republic of the Philippines. https://www.officialgazette.gov.ph/2012/08/15/republic-act-no-10173/

Ruokamo, E., Meriläinen, T., Karhinen, S., Räihä, J., Suur-Uski, P., Timonen, L., & Svento, R. (2022). The effect of information nudges on energy saving: Observations from a randomized field experiment in Finland. *Energy Policy, 161*, 112731. https://doi.org/10.1016/j.enpol.2021.112731

Sense. (n.d.). *Sense: Control your home energy use*. Retrieved November 16, 2026, from https://sense.com/

Serepas, F., Papias, I., Christakis, K., Dimitropoulos, N., & Marinakis, V. (2025). Lightweight embedded IoT gateway for smart homes based on an ESP32 microcontroller. *Computers, 14*(9), 391. https://doi.org/10.3390/computers14090391

Simon, H. A. (1955). A behavioral model of rational choice. *The Quarterly Journal of Economics, 69*(1), 99–118. https://doi.org/10.2307/1884852

Sweller, J. (1988). Cognitive load during problem solving: Effects on learning. *Cognitive Science, 12*(2), 257–285. https://doi.org/10.1207/s15516709cog1202_4

Wu, M., & Yang, B. (2026). An empirical evaluation of an occupancy-based IoT control deployment for lighting and HVAC in an office environment. *Buildings, 16*(13), 2622. https://doi.org/10.3390/buildings16132622

Yar, H., Imran, A. S., Khan, Z. A., Sajjad, M., & Kastrati, Z. (2021). Towards smart home automation using IoT-enabled edge-computing paradigm. *Sensors, 21*(14), 4932. https://doi.org/10.3390/s21144932

Yeboah, E. A., Kwegyir, D., Ajiboye, P. O., Asigri, P., Opoku, D., Edayi, K. S., Doughan, P. E. A., & Frimpong, E. A. (2026). Development of an IoT-enabled smart plug for intelligent energy monitoring in household appliances. *Journal of Electrical Systems and Information Technology, 13*(1), 61. https://doi.org/10.1186/s43067-026-00370-w

Zhou, C., Zhan, W., Huang, T., Zhao, H., & Kaner, J. (2023). An empirical study on the collaborative usability of age-appropriate smart home interface design. *Frontiers in Psychology, 14*, 1097834. https://doi.org/10.3389/fpsyg.2023.1097834
