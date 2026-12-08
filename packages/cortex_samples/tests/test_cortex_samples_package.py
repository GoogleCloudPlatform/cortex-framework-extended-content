# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Standalone structural and packaging integrity tests for cortex_samples."""

from __future__ import annotations

import pathlib
import tomllib

import yaml
from packaging.specifiers import SpecifierSet

PACKAGE_DIR = pathlib.Path(__file__).resolve().parents[1]
REPO_ROOT = PACKAGE_DIR.parents[1]
NAMESPACE = "cortex_samples"
SRC_DIR = PACKAGE_DIR / "src" / NAMESPACE


def test_pyproject_metadata_and_license() -> None:
    pyproject = tomllib.loads((PACKAGE_DIR / "pyproject.toml").read_text(encoding="utf-8"))
    eps = pyproject["project"]["entry-points"]["cortex.namespaces"]
    assert eps == {NAMESPACE: NAMESPACE}
    assert pyproject["tool"]["hatch"]["build"]["targets"]["wheel"]["packages"] == [
        f"src/{NAMESPACE}"
    ]

    pkg_license = PACKAGE_DIR / "LICENSE"
    root_license = REPO_ROOT / "LICENSE"
    assert pkg_license.is_file(), "Package LICENSE file must exist for wheel distribution."
    assert pkg_license.read_bytes() == root_license.read_bytes()


def test_pure_content_namespace_has_zero_python_files() -> None:
    py_files = sorted(SRC_DIR.rglob("*.py"))
    assert py_files == [], f"Pure-content namespace must not contain .py files: {py_files}"


def test_manifests_are_valid_yaml_with_pep440_framework_version() -> None:
    manifests = sorted(SRC_DIR.rglob("manifest.yaml"))
    assert len(manifests) >= 6
    seen_display_names: set[str] = set()
    for manifest_path in manifests:
        data = yaml.safe_load(manifest_path.read_text(encoding="utf-8"))
        assert isinstance(data, dict), f"Invalid YAML object in {manifest_path}"
        assert data.get("category"), f"Missing category in {manifest_path}"
        assert data.get("builder"), f"Missing builder in {manifest_path}"
        display_name = str(data.get("displayName") or "").strip()
        assert display_name, f"Missing displayName in {manifest_path}"
        assert display_name not in seen_display_names, f"Duplicate displayName '{display_name}'"
        seen_display_names.add(display_name)
        fw_ver = str(data.get("frameworkVersion") or "").strip()
        assert fw_ver, f"Missing frameworkVersion in {manifest_path}"
        SpecifierSet(fw_ver)


def test_config_example_is_valid_yaml_and_lists_all_products() -> None:
    cfg = yaml.safe_load((PACKAGE_DIR / "config.example.yaml").read_text(encoding="utf-8"))
    namespaces = cfg["data"]["namespaces"]
    ns_entry = next(ns for ns in namespaces if ns["name"] == NAMESPACE)
    assert ns_entry["path"] == f"../external_namespaces/packages/{NAMESPACE}/src/{NAMESPACE}"

    products = cfg["data"]["modules"]["products"]
    configured_paths = {p["modulePath"] for p in products}
    manifest_paths = {
        f"{NAMESPACE}.{'.'.join(m.parent.relative_to(SRC_DIR).parts)}"
        for m in SRC_DIR.rglob("manifest.yaml")
    }
    assert manifest_paths <= configured_paths


def test_agent_templates_reference_existing_assets() -> None:
    agents_dir = SRC_DIR / "agents"
    agent_files = sorted(agents_dir.rglob("agent_settings.yaml"))
    assert len(agent_files) >= 2
    checked_sys_instructions = 0
    checked_sql_files = 0
    for settings_path in agent_files:
        data = yaml.safe_load(settings_path.read_text(encoding="utf-8"))
        sys_inst = data.get("systemInstruction")
        assert sys_inst, f"Missing systemInstruction in {settings_path}"
        assert (settings_path.parent / sys_inst).is_file(), (
            f"Missing systemInstruction '{sys_inst}' referenced by {settings_path}"
        )
        checked_sys_instructions += 1

        golden_queries = data.get("goldenQueries") or []
        assert golden_queries, f"Expected at least one goldenQueries entry in {settings_path}"
        for gq in golden_queries:
            assert isinstance(gq, dict), f"Invalid goldenQueries entry in {settings_path}: {gq!r}"
            sql_file = gq.get("sql")
            inline_sql = gq.get("inlineSql")
            assert bool(sql_file) ^ bool(inline_sql), (
                f"Each goldenQueries entry in {settings_path} must set exactly one of "
                f"'sql' or 'inlineSql': {gq!r}"
            )
            if sql_file:
                assert (settings_path.parent / sql_file).is_file(), (
                    f"Missing golden query '{sql_file}' referenced by {settings_path}"
                )
                checked_sql_files += 1
    assert checked_sys_instructions == len(agent_files)
    assert checked_sql_files >= 11
