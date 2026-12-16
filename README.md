# M_edrive

<!-- M-DOCS:BEGIN -->
## Estado atual / Current status

> Secção gerada automaticamente a partir do código, releases e catálogo. Não implica validação física no MGU. As secções descritivas abaixo mantêm o histórico do projeto.

- **Última alteração na main:** [79df75bc](https://github.com/nunovelasco-creator/M_eDRIVE/commit/79df75bc328d4f30d85505b90256fe8afd64b1d3) — 2026-12-16
- **Código e histórico:** [Commits](https://github.com/nunovelasco-creator/M_eDRIVE/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_eDRIVE/releases) · [Testes / Actions](https://github.com/nunovelasco-creator/M_eDRIVE/actions)
- **Base upstream registada:** [f4390c44](https://github.com/cauliflowermossgrape/idrive7-apps/commit/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80)

### Versões no código / Source versions

| Componente | Versão | Fonte |
|---|---|---|
| M&#95;edrive | 2.11.26 | [Manifesto](https://github.com/nunovelasco-creator/M_eDRIVE/blob/main/apps/edrive/app.json) |

### Publicações recentes / Recent releases

- [v2.11.26](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/v2.11.26) — 2026-12-16
- [Catálogo de instalação](https://github.com/nunovelasco-creator/M_eDRIVE/releases/tag/catalog)
- [Consultar versões efetivamente disponíveis na M_STORE](https://github.com/nunovelasco-creator/M_STORE#estado-atual--current-status)

### Histórico recente / Recent changes

- [79df75bc](https://github.com/nunovelasco-creator/M_eDRIVE/commit/79df75bc328d4f30d85505b90256fe8afd64b1d3) · 2026-12-16 — Mirror original README, instructions, media and attribution while retaining M modifications
- [09f7ae84](https://github.com/nunovelasco-creator/M_eDRIVE/commit/09f7ae843df297219b2c97e22bd3541ad0a85c8a) · 2026-12-16 — Automate README status and project homepage after changes and releases
- [89a86c19](https://github.com/nunovelasco-creator/M_eDRIVE/commit/89a86c19a3dd9b50cbe838de5d99ec5cbb240348) · 2026-12-16 — Check upstream every 12 hours
- [1b11999f](https://github.com/nunovelasco-creator/M_eDRIVE/commit/1b11999f644ce2a4e63a955f66bf14e22e05f1a0) · 2026-12-16 — Enable immediate validation on workflow updates
- [e26324a7](https://github.com/nunovelasco-creator/M_eDRIVE/commit/e26324a76392563f03e085e5a41ba66518e6d03d) · 2026-12-16 — Automate non-overlapping eDrive source integration, qualification and immutable publication
- [a5040f43](https://github.com/nunovelasco-creator/M_eDRIVE/commit/a5040f430a72d97947d1c425d91795db0b93509b) · 2026-12-16 — Record verified eDrive upstream baseline for automatic updates
- [7938a150](https://github.com/nunovelasco-creator/M_eDRIVE/commit/7938a150ba6d3ef1918f76c7a6b02374546ba2ee) · 2026-12-16 — Add isolated M&#95;eDRIVE display calibration and icon overlay
- [7492dabe](https://github.com/nunovelasco-creator/M_eDRIVE/commit/7492dabe56f9f63f738936655c5b7e01deb30342) · 2026-12-16 — M&#95;edrive 2.11.26: selected custom icon for MGU, widget and Store

<!-- M-DOCS:END -->

Independent MIT-licensed adaptation of [eDrive 2.11.24](https://github.com/cauliflowermossgrape/idrive7-apps/tree/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/apps/edrive) for BMW MGU. Original author and translation credits are retained in LICENSE. Local version 2.11.26.

Only changes: app/widget name, custom icon and two HV battery display calibration settings, SOC and SOH, in percentage points (-20 to +20, step 1, default 0). The raw diagnostic readings, range/capacity calculations, charge history, 12/48 V batteries, and driving-mode control remain unmodified. Correction never writes to the vehicle. Do not treat calibrated values as independent measurements. Original app ID `edrive` retained for compatibility and history; do not install both versions concurrently. Test parked.

The app sources are in `apps/edrive`. The upstream build/runtime kit is pinned to commit `f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80`; never distribute BMW SDK files. This is a source snapshot, not an installable release until CI passes.
