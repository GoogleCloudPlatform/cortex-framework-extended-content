# Cortex Samples (`cortex_samples`)

Reference consumption data products and pre-built Conversational Analytics agent templates that compose core Google Cloud Cortex Framework (`cortex.*`) data products and external catalogs.

> **Preview Status:** Modules in `cortex_samples` are reference/preview implementations and may evolve across releases without backward-compatible output schema guarantees.

## Contents

- **SAP Consumption Data Products (`src/cortex_samples/sap/products/`)**:
  - `sales_performance`
  - `supplier_spend_analysis`
- **SAP Business Data Cloud (BDC) & Weather Risk Samples (`src/cortex_samples/sap_bdc/products/`)**:
  - `sales_performance`
  - `supplier_spend_analysis`
  - `supplier_plant_weather_risk_insights`
  - `supplier_inbound_delivery_weather_risk_insights`
- **Pre-built Conversational Analytics Agent Templates (`src/cortex_samples/agents/`)**:
  - `sap_sfdc/sales_performance_revenue_forecast`
  - `sap_bdc/inbound_logistics_risk`

## Configuration

See [`config.example.yaml`](config.example.yaml) for the complete `data.namespaces`, `data.datasets`, `data.modules.products`, and optional `conversationalAnalytics` / `gemini` snippets.
