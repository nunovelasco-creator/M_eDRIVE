# M_edrive

<!-- M-DISTRIBUTION:BEGIN -->
## Distribuição M_STORE / M_STORE distribution

**Estado verificado em 17-12-2026:** Versão **2.11.28** presente no catálogo central; ID `edrive`.

[Catálogo atual](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Estado da sincronização](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Política de integração e documentação](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

O catálogo atual prevalece sobre este registo datado. A inclusão no catálogo não constitui validação física no MGU.
<!-- M-DISTRIBUTION:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_eDRIVE — adaptação do projeto original

**Origem:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [base aceite f4390c44b0ef](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

**Alterações específicas da nossa aplicação:** Nome e ícone próprios e offsets configuráveis de SOC/SOH em pontos percentuais, apenas na visualização. As leituras reais e os cálculos originais não são alterados.

**Instalação da versão M:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status). Não instalar simultaneamente a versão original com o mesmo ID.

### Descrição e imagens do autor original

> As imagens e instruções originais documentam o upstream; não são garantia de que o layout M ou a validação física sejam idênticos.

- **eDrive** — For plug-in hybrids / EVs: real electric range that adapts to how your car is driven: the charge above the point where the engine starts, divided by what the car uses per km for driving (learned from electric-only driving, last ~60 km) plus what climate control and the on-board electrics draw per hour (heating when cold, A/C when hot, learned per outside-temperature band while standing or creeping with the engine off). Driving is learned per speed band (under 35, 35-60, 60-85, 85-110, over 110 km/h) and the range uses your current pace, so motorway driving shows less range than town. The climate's draw is also learned while driving (what it uses above the same speed with the climate off), seat and steering-wheel heating are counted from their levels, and an Energy page shows use per speed band, where the power goes now (driving, climate, seats, wheel, on-board, with the km each costs), the car's own power distribution figures and the HV battery temperature (also on the Range page). The climate draw costs range by the hour, so it costs more of it in slow traffic; the screen shows it in kW and the km it costs. Whether climate control is on comes from the car itself (ClimateMaster `statusClimateSystemOn`): switched off, only the on-board electrics (learned separately, typically 0.3 kW) are taken off and the range goes up; switched on, it goes down again (shown as CLIMATE ON / CLIMATE OFF, with A/C when the A/C button is on). Until it has learned, the range comes from the outside temperature (a full battery gives 50 km at 20 °C, 40-45 km at 10 °C, 30-38 km at 0 °C, 20-30 km at -10 °C, scaled to your own 20 °C range), shown with its low-high spread, battery health (SOH: how much a full charge holds compared to new, in % and kWh) and the energy in the battery now (kWh; the battery size when new is a setting, e.g. 12 kWh for a 330e / 530e, 24 kWh for an X5 45e). Also shows the last HV battery charge (+%, kWh, km added; a charge done while the head unit slept shows at the next start; one charge from plugging in until the car drives off, however often the car wakes during it) and the 12 V battery voltage. A charge log page lists every charge (date, % and kWh added, range added, cost from your electricity price, 0.25 €/kWh by default) with monthly / all-time totals and a 14-day chart. It finds the car's system by itself (or set Drive system): on a plug-in hybrid all of the above; on a fully electric car (BEV, made for the iX3 G08: found by itself when the battery unit reports more than 45 kWh usable, or set Drive system to Fully electric) the same pages without the engine: the range counts down to 0 % (or a set 5-20 %) and is learned from all driving, the charge comes from `E5CE` (the iX3 answers `DDBC` with zero bytes), the kWh per % and the health from the battery's own usable kWh (`E5C7`) against the usable kWh when new (74 kWh by default), the live power from `E54D` x `E561` (or a voltage estimated from the charge, shown with ~), the Battery page's cells from the lowest and highest cell's charge when no cell voltages answer, slow AC charges are logged too, and the engine and gearbox units are never asked (the iX3's identifiers, their scaling and the replies `test_edrive.js` uses come from the [OBDb](https://github.com/OBDb) captures of the [iX3](https://github.com/OBDb/BMW-iX3) and [iX](https://github.com/OBDb/BMW-iX), CC BY-SA 4.0); on a 48 V mild hybrid (no high-voltage battery, the 48 V battery answers) a page of its own with the 48 V battery's charge, voltage, power, health and temperature, the DC/DC converter's mode and both its sides, and the 12 V battery; on a car with neither, the 12 V battery: its state of charge as the DME's energy management keeps it (40AD) with the Ah left and the five values before it, the capacity registered in the DME (40A9), the voltage with what the battery is doing (CHARGING, REGEN when it charges while the car slows down, SUPPLYING while the alternator rests), the battery sensor's current and power or, on DMEs that give none (a G20 320i's answers 402B with all FF and refuses F442), the voltage of the last 2 minutes, health, temperature, the alternator's current and this drive's regen and charging time; a History page with the last hour's voltage and current (or charge) and the time the battery spent per charge band. The voltage keeps coming from the source that answered (F442, OBD 42, the gearbox unit, ...). Read-only; parked (not driven for 3 min, the page not used for 10 min) it stops reading so the car can sleep. Two writes, both off by default: the setting Battery Control at every start (plug-in hybrid) switches the car to Battery Control once each time it becomes ready to drive, as the car's eDrive button does, and only from Hybrid, the mode it starts in; a mode the driver chose is left as it is. The setting Sport at a low charge (plug-in hybrid) switches a plug-in hybrid from Electric or Hybrid to the Sport mode you pick once the charge falls to the level you set, once per drive, so some charge is kept for later. Charge and SOH are read from the battery control unit over UDS; a Diagnostics page shows the raw replies so the DIDs can be adjusted per model in `app.json`.

- **eDrive: live pages** — eDrive's live values (`apps/edrive/live.js`), set up for the X5 xDrive45e (24 kWh) and adjustable for other plug-in hybrids. **Battery:** the HV battery's power now in kW (pack voltage x current from the battery unit, read every second; + driving, - regen or charging) on a bar from the most regen to the most drive power the battery allows right now, a two-minute trace, cell temperature and coolant; every cell's voltage as a bar (lowest / highest marked, the spread between them); and this drive: energy used, regen, net, how much of it went to driving and to the climate, and peaks (Reset drive totals in the menu starts a new one). **Climate on the Energy page:** standing still with the engine off and not plugged in, the pack feeds only the car's own consumers, so that draw minus the on-board baseline (learned with the climate off) is what heating / A/C really use; the Energy page's climate row shows that measurement (or the climate unit's own figures) instead of the estimate. Values come from the battery unit (SME) over UDS: `DD68` pack voltage, `DD69` current, `DDBF` cell voltages, `DDC0` cell temperatures, `DD6C` coolant, `DD7D` current limits (BMW's identifiers as OVMS decodes them on the i3); a Diagnostics page shows the replies, and `powerSign` flips the direction if a car reports current the other way. The **home-screen widget** (`startWidget`) shows live power, state, V / A, charge, a power bar, cells and this drive (big widget), or the same as text lines (small one) (Home-screen widget: picture keeps it clear of the HMI's fade at the edges: Medium or Small); the Battery unit and Scan pages come with the Diagnostics pages setting.

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive_log.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive2.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive2_battery.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive_48v.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive_12v.png)

![Original edrive screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/docs/screens/edrive_12v_history.png)

[Documentação e instruções originais completas](docs/upstream/README.md) · [Licença original](docs/upstream/LICENSE.original)
[Documentação original mais recente — ainda não necessariamente integrada](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

<!-- M-DOCS:BEGIN -->
## Estado atual / Current status

> Secção gerada automaticamente a partir do código, releases e catálogo. Não implica validação física no MGU. As secções descritivas abaixo mantêm o histórico do projeto.

- **Última alteração na main:** [09ef5f87](https://github.com/nunovelasco-creator/M_eDRIVE/commit/09ef5f870f10fb04b9901408f66c621b0af3f918) — 2026-12-16
- **Código e histórico:** [Commits](https://github.com/nunovelasco-creator/M_eDRIVE/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_eDRIVE/releases) · [Testes / Actions](https://github.com/nunovelasco-creator/M_eDRIVE/actions)
- **Base upstream registada:** [f4390c44](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

### Versões no código / Source versions

| Componente | Versão | Fonte |
|---|---|---|
| M&#95;edrive | 2.11.28 | [Manifesto](https://github.com/nunovelasco-creator/M_eDRIVE/blob/main/apps/edrive/app.json) |

### Publicações recentes / Recent releases

- [v2.11.28](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/v2.11.28) — 2026-12-16
- [v2.11.27](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/v2.11.27) — 2026-12-16
- [v2.11.26](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/v2.11.26) — 2026-12-16
- [Catálogo de instalação](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/catalog)
- [Consultar versões efetivamente disponíveis na M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status)

### Histórico recente / Recent changes

- [09ef5f87](https://github.com/nunovelasco-creator/M_eDRIVE/commit/09ef5f870f10fb04b9901408f66c621b0af3f918) · 2026-12-16 — docs: mirror original application documentation
- [75106827](https://github.com/nunovelasco-creator/M_eDRIVE/commit/7510682784dbdc9f397aa4286650abbec1bdb684) · 2026-12-16 — Move the Charge percentage lower without changing the SOH
- [29d94fad](https://github.com/nunovelasco-creator/M_eDRIVE/commit/29d94fad0a4242f43fc14234dd6277b15a0bd2f0) · 2026-12-16 — Publish qualified local eDrive corrections without waiting for upstream
- [af252813](https://github.com/nunovelasco-creator/M_eDRIVE/commit/af25281309ab378e6aaaf20425c252df30778431) · 2026-12-16 — Apply display offsets consistently and improve launcher focus visibility
- [41795442](https://github.com/nunovelasco-creator/M_eDRIVE/commit/417954423d37062731ddabd3e8341b5be66e7fec) · 2026-12-16 — Serialize README and upstream documentation jobs to prevent concurrent writes
- [ac22c3c4](https://github.com/nunovelasco-creator/M_eDRIVE/commit/ac22c3c47141420a3444bc908af099c7f2d10283) · 2026-12-16 — docs: mirror original application documentation
- [79df75bc](https://github.com/nunovelasco-creator/M_eDRIVE/commit/79df75bc328d4f30d85505b90256fe8afd64b1d3) · 2026-12-16 — Mirror original README, instructions, media and attribution while retaining M modifications
- [09f7ae84](https://github.com/nunovelasco-creator/M_eDRIVE/commit/09f7ae843df297219b2c97e22bd3541ad0a85c8a) · 2026-12-16 — Automate README status and project homepage after changes and releases

<!-- M-DOCS:END -->

Independent MIT-licensed adaptation of [eDrive 2.11.24](https://github.com/cauliflowermossgrape/idrive7-apps/tree/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/apps/edrive) for BMW MGU. Original author and translation credits are retained in LICENSE. Local version 2.11.26.

Only changes: app/widget name, custom icon and two HV battery display calibration settings, SOC and SOH, in percentage points (-20 to +20, step 1, default 0). The raw diagnostic readings, range/capacity calculations, charge history, 12/48 V batteries, and driving-mode control remain unmodified. Correction never writes to the vehicle. Do not treat calibrated values as independent measurements. Original app ID `edrive` retained for compatibility and history; do not install both versions concurrently. Test parked.

The app sources are in `apps/edrive`. The upstream build/runtime kit is pinned to commit `f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80`; never distribute BMW SDK files. This is a source snapshot, not an installable release until CI passes.
