# 06 — System Details Index

The new folder does not contain the full source tree. Read it from the parent workspace only when the paper needs a system fact.

## Paths

| Need | Where |
|---|---|
| Specification index | `../docs/spec/INDEX.md` |
| Authoritative system spec | `../docs/spec/` — open only the relevant section file |
| Interfaces, topics, fields, pins | `../docs/contracts.md` |
| Design rationale | `../docs/design-decisions.md` |
| Build order | `../docs/build_order.md` |
| Deferred tests and implementation notes | `../docs/deferred-testing.md` |
| Current project status | `../_agent/STATUS.md` |
| Failed approaches | `../_agent/FINDINGS.md` |
| Hub firmware | `../smartsaver_hub/` |
| Wireless module firmware | `../smartsaver_module/` |
| History Server code | `../server/` |
| Schematic walkthrough | `../docs/kicad-system-schematic-walkthrough.md` |
| Legacy paper | `../docs/paper/SmartSaver.md` — do **not** use as the current source |

## What each area contains

### `../docs/spec/`

Authoritative behavior. Code comments cite section numbers such as “section 6.4.” Use `INDEX.md` to map a section to a file, then read only that section.

Key sections likely needed:

- Taxonomy and capabilities
- System architecture
- Protocol and pairing
- Parts registry
- Rule engine
- Web server and dashboard
- Storage and backup
- Wireless modules
- History Server
- Testing and deferred items

### `../smartsaver_hub/`

- `smartsaver_hub.ino` — boot, preferences, main loop, wiring
- `parts_registry.*` — part and rule records
- `hub_webserver.*` — routes and dashboard API
- `wired_parts.*` — sensor and actuator services
- `protocol.h` — packet shape and ESP-NOW constants
- `web_html.h`, `web_js.h` — embedded dashboard

### `../smartsaver_module/`

- `smartsaver_module.ino` — module entry point
- `module_core.*` — capability loop, ESP-NOW, relay/motion behavior
- `protocol.h` — must remain byte-identical to the Hub copy

### `../server/`

Python standard-library server and SQLite schema. Designed, not deployed. Do not describe it as live.

## How to read without wasting tokens

1. Use `grep` for the exact field, route, or function.
2. Read the matching header or spec section, not the whole file.
3. Use `read` with `offset` and `limit`.
4. If a spec section is long, read only the relevant subsection.
5. Do not open `web_html.h`, `web_js.h`, or the full `.ino` unless the task depends on their contents.
6. Do not read images or binary files unless visual accuracy is required.
7. Never run the system or flash hardware unless the user explicitly asks.

## Known system limitations

- History Server is not deployed.
- No metered current or voltage sensing; energy is estimated from declared wattage.
- ESP-NOW is unencrypted in this build.
- Relay boots OFF.
- Sensor modules never parse commands.
- No permanent mains installation was evaluated.
- No OTA updates or mobile app.
- Rule engine is one trigger + one action, not multi-condition.
- `protocol.h` exists in both firmware folders and must stay identical.

## Conflict rule

If code and spec disagree, the spec wins for the paper’s description. Report the conflict rather than silently following the code.
