# Google Cloud Cortex Framework — Extended Content

## Overview

This repository hosts optional preview data product namespaces, legacy v6 compatibility models, and dependent conversational analytics data agent templates that extend the core [Google Cloud Cortex Framework](https://github.com/GoogleCloudPlatform/cortex-framework) repository.

Using **Git submodules** (or a local checkout) alongside Cortex Framework's [extensibility architecture](https://docs.cloud.google.com/cortex/docs/extensibility-guide-namespaces#external-namespaces), you can selectively mount and deploy extended content inside your existing Cortex Framework workspace while keeping core GA modules (`cortex.*`) cleanly separated from optional extensions.

**Support & stability notice:** Unless noted otherwise in a package's own documentation, content in this repository consists of **reference samples, preview features, or legacy compatibility layers** and may change between releases independently of the core Cortex Framework GA release cycle. Pin a specific Git commit or tag in your submodule to control upgrades.

Please refer to the [Cortex Framework public documentation](https://docs.cloud.google.com/cortex/docs/overview) and the [core repository README](https://github.com/GoogleCloudPlatform/cortex-framework/blob/main/README.md) for platform architecture, prerequisites, and full deployment guides.

## Available content

- [**`cortex_samples`**](packages/cortex_samples) *(Preview / Reference)*: Reference consumption data products across SAP, SAP Business Data Cloud, and BigQuery sharing, plus dependent [prebuilt data agent templates](https://docs.cloud.google.com/cortex/docs/conversational-analytics#prebuilt-agent-templates) (`Sales Performance & Revenue Forecast Assistant` and `SAP Inbound Logistics Risk Agent`). See [Solution samples](https://docs.cloud.google.com/cortex/docs/solution-samples/overview) and [`config.example.yaml`](packages/cortex_samples/config.example.yaml).
- [**`cortex_v6_compatibility`**](packages/cortex_v6_compatibility) *(Compatibility layer)*: Schema-compatible SAP ECC and S/4HANA reporting views preserving legacy Cortex Framework v6 signatures on top of a Cortex v7 foundation (`master_data`, `accounts_payable`, `finance`, `inventory`, `purchasing`, `sales`). See [Version 6 compatibility](https://docs.cloud.google.com/cortex/docs/v6-compatibility) and [`config.example.yaml`](packages/cortex_v6_compatibility/config.example.yaml).

## Core framework compatibility

Each module `manifest.yaml` declares a PEP 440 `frameworkVersion` constraint validated automatically during `uv run cortex-build` and `uv run cortex-compile` (requires Cortex Framework `>=7.2.0`):

- **`main` branch:** Compatible with Cortex Framework `>=7.2.0,<8.0.0`.

## Getting started

Requires an initialized [Google Cloud Cortex Framework](https://github.com/GoogleCloudPlatform/cortex-framework) workspace with `git` and `uv`. For full setup options—including `git clone` without submodules, single-package sparse checkout, Python wheel installation, and agent deployment—see [Add external namespaces](https://docs.cloud.google.com/cortex/docs/prerequisites#external-namespaces) and the [External namespaces guide](https://docs.cloud.google.com/cortex/docs/extensibility-guide-namespaces#external-namespaces).

### 1. Mount this repository at `external_namespaces/`

From the root of your Cortex Framework workspace, mount this repository as a Git submodule:

```bash
git submodule add https://github.com/GoogleCloudPlatform/cortex-framework-extended-content.git external_namespaces
```

*(When cloning an existing workspace, run `git submodule update --init --recursive`. Optional: materialize only one package with `git -C external_namespaces sparse-checkout set packages/cortex_samples`.)*

### 2. Register namespaces in `config/config.yaml`

Only namespaces explicitly listed under `data.namespaces` and enabled in `data.modules` are built or deployed (unregistered sibling packages remain inert):

```yaml
data:
  namespaces:
    - name: cortex
    - name: cortex_samples
      path: ../external_namespaces/packages/cortex_samples/src/cortex_samples
    - name: cortex_v6_compatibility
      path: ../external_namespaces/packages/cortex_v6_compatibility/src/cortex_v6_compatibility
```

### 3. Enable modules and deploy

Copy the desired dataset, product, or agent entries from each package's `config.example.yaml` into `config/config.yaml` and run the core CLI:

```bash
uv run cortex-build-and-deploy --config config/config.yaml --create-datasets
```

To customize extended content (manually or via Cortex Framework's [agentic skills](https://docs.cloud.google.com/cortex/docs/agentic-skills-for-data-product-building)), extend models in your own local custom namespace rather than editing files inside `external_namespaces/`. For dependent conversational analytics agents, see [Prebuilt agent templates](https://docs.cloud.google.com/cortex/docs/conversational-analytics#prebuilt-agent-templates).

## Telemetry

Modules deployed from this repository execute through the core Cortex Framework CLI and honor the same telemetry settings and opt-out controls (`--disable-telemetry` or `uv run cortex-config telemetry disable`). See the [telemetry documentation](https://docs.cloud.google.com/cortex/docs/telemetry) for details.

## Support

- **Core Cortex Framework documentation & support:** See the [Cortex Framework documentation](https://docs.cloud.google.com/cortex/docs/overview) and [Cortex Framework support](https://docs.cloud.google.com/cortex/docs/support-v7).

## License

Licensed under the Apache 2.0 License. See [LICENSE](LICENSE) for details.
