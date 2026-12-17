# Synchronizing shared Victron terms

November 28, 2026 · Home Assistant Core 1d07105b760c73093145526a51758938e87cc658 · Verified through the Lokalise API.

Victron’s Swedish manual uses **BatterySafe-läge** and **bulkladdning**. Each shared term has eight synchronized state keys. The Swedish BMV manual uses **djupaste urladdning** for the historical battery monitor reading. See [BatterySafe-läge](https://www.victronenergy.com/media/pg/Quattro-II_2x_120V/sv/configuration.html), [bulkladdning](https://www.victronenergy.com/media/pg/Quattro-II_230V/sv/operation.html), [djupaste urladdning](https://www.victronenergy.com/upload/documents/Manual-VBC-12-24-48-EN-NL-FR-DE-ES-SE.pdf).

## Full keys

### 828725945 · `component::victron_gx::entity::sensor::charger_state::state::battery_safe`

- Source: Battery Safe
- Before: Battery Safe
- After: BatterySafe-läge
- Lokalise target ID: `8123038947`
- **Review note** — The charger and alternator states use the same BatterySafe term from Victron’s Swedish manual.

### 828725974 · `component::victron_gx::entity::sensor::dcdc_state::state::battery_safe`

- Source: Battery Safe
- Before: Battery Safe
- After: BatterySafe-läge
- Lokalise target ID: `8123040803`
- **Review note** — The DC/DC charger state uses the shared BatterySafe term from Victron’s Swedish manual.

### 828725946 · `component::victron_gx::entity::sensor::charger_state::state::bulk`

- Source: Bulk
- Before: Bulkfas
- After: Bulkladdning
- Lokalise target ID: `8123039011`
- **Review note** — The charger state uses Victron’s Swedish term for the Bulk stage.

### 828725975 · `component::victron_gx::entity::sensor::dcdc_state::state::bulk`

- Source: Bulk
- Before: Bulkfas
- After: Bulkladdning
- Lokalise target ID: `8123040867`
- **Review note** — The DC/DC charger state uses Victron’s Swedish term for the Bulk stage.

### 828726161 · `component::victron_gx::entity::sensor::inverter_state::state::battery_safe`

- Source: Battery Safe
- Before: Battery Safe
- After: BatterySafe-läge
- Lokalise target ID: `8123052771`
- **Review note** — Victron calls the feature BatterySafe-läge in Swedish. All eight state keys use the same term.

### 828726228 · `component::victron_gx::entity::sensor::multi_state::state::battery_safe`

- Source: Battery Safe
- Before: Battery Safe
- After: BatterySafe-läge
- Lokalise target ID: `8123057059`
- **Review note** — Victron calls the feature BatterySafe-läge in Swedish. All eight state keys use the same term.

### 828726313 · `component::victron_gx::entity::sensor::solarcharger_state::state::battery_safe`

- Source: Battery Safe
- Before: Battery Safe
- After: BatterySafe-läge
- Lokalise target ID: `8123062499`
- **Review note** — Victron calls the feature BatterySafe-läge in Swedish. All eight state keys use the same term.

### 828726508 · `component::victron_gx::entity::sensor::system_state::state::battery_safe`

- Source: Battery Safe
- Before: Battery Safe
- After: BatterySafe-läge
- Lokalise target ID: `8123074979`
- **Review note** — Victron calls the feature BatterySafe-läge in Swedish. All eight state keys use the same term.

### 828726658 · `component::victron_gx::entity::sensor::vebus_inverter_state::state::battery_safe`

- Source: Battery Safe
- Before: Battery Safe
- After: BatterySafe-läge
- Lokalise target ID: `8123084579`
- **Review note** — Victron calls the feature BatterySafe-läge in Swedish. All eight state keys use the same term.

### 836505136 · `component::victron_gx::common::battery_safe`

- Source: Battery Safe
- Before: Battery Safe
- After: BatterySafe-läge
- Lokalise target ID: `8264144710`
- **Review note** — Victron calls the feature BatterySafe-läge in Swedish. All eight state keys use the same term.

### 828726162 · `component::victron_gx::entity::sensor::inverter_state::state::bulk`

- Source: Bulk
- Before: Bulkfas
- After: Bulkladdning
- Lokalise target ID: `8123052835`
- **Review note** — Victron uses bulkladdning and bulkläge in Swedish. Bulkladdning is clearer than Bulkfas. All eight state keys use the same term.

### 828726229 · `component::victron_gx::entity::sensor::multi_state::state::bulk`

- Source: Bulk
- Before: Bulkfas
- After: Bulkladdning
- Lokalise target ID: `8123057123`
- **Review note** — Victron uses bulkladdning and bulkläge in Swedish. Bulkladdning is clearer than Bulkfas. All eight state keys use the same term.

### 828726314 · `component::victron_gx::entity::sensor::solarcharger_state::state::bulk`

- Source: Bulk
- Before: Bulkfas
- After: Bulkladdning
- Lokalise target ID: `8123062563`
- **Review note** — Victron uses bulkladdning and bulkläge in Swedish. Bulkladdning is clearer than Bulkfas. All eight state keys use the same term.

### 828726509 · `component::victron_gx::entity::sensor::system_state::state::bulk`

- Source: Bulk
- Before: Bulkfas
- After: Bulkladdning
- Lokalise target ID: `8123075043`
- **Review note** — Victron uses bulkladdning and bulkläge in Swedish. Bulkladdning is clearer than Bulkfas. All eight state keys use the same term.

### 828726659 · `component::victron_gx::entity::sensor::vebus_inverter_state::state::bulk`

- Source: Bulk
- Before: Bulkfas
- After: Bulkladdning
- Lokalise target ID: `8123084643`
- **Review note** — Victron uses bulkladdning and bulkläge in Swedish. Bulkladdning is clearer than Bulkfas. All eight state keys use the same term.

### 836505139 · `component::victron_gx::common::bulk`

- Source: Bulk
- Before: Bulkfas
- After: Bulkladdning
- Lokalise target ID: `8264144902`
- **Review note** — Victron uses bulkladdning and bulkläge in Swedish. Bulkladdning is clearer than Bulkfas. All eight state keys use the same term.
