# M_edrive

Independent MIT-licensed adaptation of [eDrive 2.11.24](https://github.com/cauliflowermossgrape/idrive7-apps/tree/f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80/apps/edrive) for BMW MGU. Original author and translation credits are retained in LICENSE. Local version 2.11.26.

Only changes: app/widget name, custom icon and two HV battery display calibration settings, SOC and SOH, in percentage points (-20 to +20, step 1, default 0). The raw diagnostic readings, range/capacity calculations, charge history, 12/48 V batteries, and driving-mode control remain unmodified. Correction never writes to the vehicle. Do not treat calibrated values as independent measurements. Original app ID `edrive` retained for compatibility and history; do not install both versions concurrently. Test parked.

The app sources are in `apps/edrive`. The upstream build/runtime kit is pinned to commit `f4390c44b0ef2a6fd48a4ea2f3a2002b9f58ab80`; never distribute BMW SDK files. This is a source snapshot, not an installable release until CI passes.
