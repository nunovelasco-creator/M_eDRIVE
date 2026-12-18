# M_edrive

<!-- M-PROJECT-UPDATE:BEGIN -->
<img src="apps/edrive/icon.png" alt="M_eDRIVE launcher icon" width="144" />

## Latest project update — 2026-12-18

Configurable display-only SOC/SOH offsets in percentage points; raw HV readings and original calculations remain unchanged. The approved HD launcher was qualified in the source package 2.11.30; the central 2.11.31 package uses native-size artwork.

[Approved HD icon master](https://github.com/nunovelasco-creator/M_STORE/blob/main/branding/hd-352/M_eDrive.png) · [Source history](https://github.com/nunovelasco-creator/M_eDRIVE/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_eDRIVE/releases)
<!-- M-PROJECT-UPDATE:END -->


<!-- M-DISTRIBUTION:BEGIN -->
## M_STORE distribution

**Status checked on 2026-12-18:** **M_edrive 2.11.31** is present in the central catalog (installation ID `edrive`). Available in catalog. The central package version may differ from the source release; catalog inclusion does not itself establish physical validation.

[Current catalog](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Sync status](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

The live catalog takes precedence over this dated snapshot.
<!-- M-DISTRIBUTION:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_eDRIVE — adaptation of the original project

**Upstream:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [accepted baseline f4390c44b0ef](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

**M-specific changes:** Custom name and icon, plus configurable display-only SOC/SOH offsets in percentage points. Raw readings and original calculations remain unchanged.

**Installing the M edition:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status). Do not install the original edition with the same ID at the same time.

### Original description and screenshots

> Original screenshots and instructions describe the upstream project; they do not establish identical M layouts or physical validation.

- **eDrive** — For plug-in hybrids / EVs: real electric range that adapts to how your car is driven: the charge above the point where the engine starts, divided by what the car uses per km for driving (learned from electric-only driving, last ~60 km) plus what climate control and the on-board electrics draw per hour (heating when cold, A/C when hot, learned per outside-temperature band while standing or creeping with the engine off). Driving is learned per speed band (under 35, 35-60, 60-85, 85-110, over 110 km/h) and the range uses your current pace, so motorway driving shows less range than town. The climate's draw is also learned while driving (what it uses above the same speed with the climate off), seat and steering-wheel heating are counted from their levels, and an Energy page shows use per speed band, where the power goes now (driving, climate, seats, wheel, on-board, with the km each costs), the car's own power distribution figures and the HV battery temperature (also on the Range page). The climate draw costs range by the hour, so it costs more of it in slow traffic; the screen shows it in kW and the km it costs. Whether climate control is on comes from the car itself (ClimateMaster `statusClimateSystemOn`): switched off, only the on-board electrics (learned separately, typically 0.3 kW) are taken off and the range goes up; switched on, it goes down again (shown as CLIMATE ON / CLIMATE OFF, with A/C when the A/C button is on). Until it has learned, the range comes from the outside temperature (a full battery gives 50 km at 20 °C, 40-45 km at 10 °C, 30-38 km at 0 °C, 20-30 km at -10 °C, scaled to your own 20 °C range), shown with its low-high spread, battery health (SOH: how much a full charge holds compared to new, in % and kWh) and the energy in the battery now (kWh; the battery size when new is a setting, e.g. 12 kWh for a 330e / 530e, 24 kWh for an X5 45e). Also shows the last HV battery charge (+%, kWh, km added; a charge done while the head unit slept shows at the next start; one charge from plugging in until the car drives off, however often the car wakes during it) and the 12 V battery voltage. A charge log page lists every charge (date, % and kWh added, range added, cost from your electricity price, 0.25 €/kWh by default) with monthly / all-time totals and a 14-day chart. It finds the car's system by itself (or set Drive system): on a plug-in hybrid all of the above; on a fully electric car (BEV, made for the iX3 G08: found by itself when the battery unit reports more than 45 kWh usable, or set Drive system to Fully electric) the same pages without the engine: the range counts down to 0 % (or a set 5-20 %) and is learned from all driving, the charge comes from `E5CE` (the iX3 answers `DDBC` with zero bytes), the kWh per % and the health from the battery's own usable kWh (`E5C7`) against the usable kWh when new (74 kWh by default), the live power from `E54D` x `E561` (or a voltage estimated from the charge, shown with ~), the Battery page's cells from the lowest and highest cell's charge when no cell voltages answer, slow AC charges are logged too, and the engine and gearbox units are never asked (the iX3's identifiers, their scaling and the replies `test_edrive.js` uses come from the [OBDb](https://github.com/OBDb) captures of the [iX3](https://github.com/OBDb/BMW-iX3) and [iX](https://github.com/OBDb/BMW-iX), CC BY-SA 4.0); on a 48 V mild hybrid (no high-voltage battery, the 48 V battery answers) a page of its own with the 48 V battery's charge, voltage, power, health and temperature, the DC/DC converter's mode and both its sides, and the 12 V battery; on a car with neither, the 12 V battery: its state of charge as the DME's energy management keeps it (40AD) with the Ah left and the five values before it, the capacity registered in the DME (40A9), the voltage with what the battery is doing (CHARGING, REGEN when it charges while the car slows down, SUPPLYING while the alternator rests), the battery sensor's current and power or, on DMEs that give none (a G20 320i's answers 402B with all FF and refuses F442), the voltage of the last 2 minutes, health, temperature, the alternator's current and this drive's regen and charging time; a History page with the last hour's voltage and current (or charge) and the time the battery spent per charge band. The voltage keeps coming from the source that answered (F442, OBD 42, the gearbox unit, ...). Read-only; parked (not driven for 3 min, the page not used for 10 min) it stops reading so the car can sleep. Two writes, both off by default: the setting Battery Control at every start (plug-in hybrid) switches the car to Battery Control once each time it becomes ready to drive, as the car's eDrive button does, and only from Hybrid, the mode it starts in; a mode the driver chose is left as it is. The setting Sport at a low charge (plug-in hybrid) switches a plug-in hybrid from Electric or Hybrid to the Sport mode you pick once the charge falls to the level you set, once per drive, so some charge is kept for later. Charge and SOH are read from the battery control unit over UDS; a Diagnostics page shows the raw replies so the DIDs can be adjusted per model in `app.json`.

- **eDrive: live pages** — eDrive's live values (`apps/edrive/live.js`), set up for the X5 xDrive45e (24 kWh) and adjustable for other plug-in hybrids. **Battery:** the HV battery's power now in kW (pack voltage x current from the battery unit, read every second; + driving, - regen or charging) on a bar from the most regen to the most drive power the battery allows right now, a two-minute trace, cell temperature and coolant; every cell's voltage as a bar (lowest / highest marked, the spread between them); and this drive: energy used, regen, net, how much of it went to driving and to the climate, and peaks (Reset drive totals in the menu starts a new one). **Climate on the Energy page:** standing still with the engine off and not plugged in, the pack feeds only the car's own consumers, so that draw minus the on-board baseline (learned with the climate off) is what heating / A/C really use; the Energy page's climate row shows that measurement (or the climate unit's own figures) instead of the estimate. Values come from the battery unit (SME) over UDS: `DD68` pack voltage, `DD69` current, `DDBF` cell voltages, `DDC0` cell temperatures, `DD6C` coolant, `DD7D` current limits (BMW's identifiers as OVMS decodes them on the i3); a Diagnostics page shows the replies, and `powerSign` flips the direction if a car reports current the other way. The **home-screen widget** (`startWidget`) shows live power, state, V / A, charge, a power bar, cells and this drive (big widget), or the same as text lines (small one) (Home-screen widget: picture keeps it clear of the HMI's fade at the edges: Medium or Small); the Battery unit and Scan pages come with the Diagnostics pages setting.

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive_log.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive2.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive2_battery.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive_48v.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive_12v.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive_12v_history.png)

[Full original documentation and instructions](docs/upstream/README.md) · [Original license](docs/upstream/LICENSE.original)
[Latest original documentation — not necessarily integrated](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

<!-- M-DOCS:BEGIN -->
## Current status

> Automatically generated from source, releases and catalog. This does not imply physical MGU validation. The descriptive sections below preserve project history.

- **Latest change on main:** [01399377](https://github.com/nunovelasco-creator/M_eDRIVE/commit/013993774a3b4888fbec3ab18033a432d1e20433) — 2026-12-18
- **Code and history:** [Commits](https://github.com/nunovelasco-creator/M_eDRIVE/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_eDRIVE/releases) · [Tests / Actions](https://github.com/nunovelasco-creator/M_eDRIVE/actions)
- **Recorded upstream baseline:** [f4390c44](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

### Source versions

| Component | Version | Source |
|---|---|---|
| M&#95;edrive | 2.11.30 | [Manifest](https://github.com/nunovelasco-creator/M_eDRIVE/blob/main/apps/edrive/app.json) |

### Recent releases

- [v2.11.30](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/v2.11.30) — 2026-12-17
- [v2.11.29](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/v2.11.29) — 2026-12-17
- [v2.11.28](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/v2.11.28) — 2026-12-16
- [v2.11.27](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/v2.11.27) — 2026-12-16
- [v2.11.26](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/v2.11.26) — 2026-12-16
- [Installation catalog](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/catalog)
- [See versions actually available in M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status)

### Recent changes

- [01399377](https://github.com/nunovelasco-creator/M_eDRIVE/commit/013993774a3b4888fbec3ab18033a432d1e20433) · 2026-12-18 — docs: mirror original application documentation
- [7c98d4a9](https://github.com/nunovelasco-creator/M_eDRIVE/commit/7c98d4a9c3d6db78b6dab765acbe0bcc9743d23b) · 2026-12-17 — docs: mirror original application documentation
- [d467a7d9](https://github.com/nunovelasco-creator/M_eDRIVE/commit/d467a7d99c69a6ca43963a6edb047e4faf196184) · 2026-12-17 — Qualify approved HD icon as new immutable 2.11.30 package
- [fc604a24](https://github.com/nunovelasco-creator/M_eDRIVE/commit/fc604a245e8c600eb268ff675660a634bbb0b29f) · 2026-12-17 — Integrate approved M&#95;STORE HD 352px launcher icon
- [072ac4b8](https://github.com/nunovelasco-creator/M_eDRIVE/commit/072ac4b8b100ed9f84d46bbb140561d6df34a492) · 2026-12-17 — Apply user-approved premium M&#95;eDRIVE launcher icon &#40;2.11.29&#41;
- [d3e9b3a8](https://github.com/nunovelasco-creator/M_eDRIVE/commit/d3e9b3a84067e802b84ba733225177a813ecfa5e) · 2026-12-17 — docs: mirror original application documentation
- [b6c00dcf](https://github.com/nunovelasco-creator/M_eDRIVE/commit/b6c00dcf7d6a64a13311e4de6c86f0af676b24f9) · 2026-12-17 — docs: mirror original application documentation
- [97e8afe4](https://github.com/nunovelasco-creator/M_eDRIVE/commit/97e8afe483d98aaea9e46ff0ab5944bad6325d7b) · 2026-12-17 — docs: keep generated English strings safe in Python templates

<!-- M-DOCS:END -->

Independent MIT-licensed adaptation of [eDrive 2.11.24](https://github.com/cauliflowermossgrape/idrive7-apps/tree/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/apps/edrive) for BMW MGU. Original author and translation credits are retained in LICENSE. See the source and distribution versions above.

Only changes: app/widget name, custom icon and two HV battery display calibration settings, SOC and SOH, in percentage points (-20 to +20, step 1, default 0). The raw diagnostic readings, range/capacity calculations, charge history, 12/48 V batteries, and driving-mode control remain unmodified. Correction never writes to the vehicle. Do not treat calibrated values as independent measurements. Original app ID `edrive` retained for compatibility and history; do not install both versions concurrently. Test parked.

The app sources are in `apps/edrive`. The upstream build/runtime kit is pinned to commit `f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80`; never distribute BMW SDK files. The source snapshot itself is not an installation package; use eligible packages in M_STORE.
