#
# Licensed to the Apache Software Foundation (ASF) under one or more
# contributor license agreements.  See the NOTICE file distributed with
# this work for additional information regarding copyright ownership.
# The ASF licenses this file to You under the Apache License, Version 2.0
# (the "License"); you may not use this file except in compliance with
# the License.  You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
"""
Analyze Lua modules under the apisix/ directory and generate a Markdown overview
of the public API surface (modules, exported fields and functions). It writes
both an English and a Chinese version into docs/en/latest/code-map.md and
docs/zh/latest/code-map.md respectively.

This script does static text parsing and doesn't execute any Lua code.
It aims to provide a helpful map for contributors rather than perfect API docs.
"""
from __future__ import annotations

import os
import re
import sys
from typing import Dict, List, Optional, Tuple

RE_FUNCTION_DEF = re.compile(r"^\s*function\s+_M\.([A-Za-z_][A-Za-z0-9_]*)\s*\(")
RE_FUNCTION_ASSIGNED = re.compile(r"^\s*_M\.([A-Za-z_][A-Za-z0-9_]*)\s*=\s*function\s*\(")
RE_LOCAL_M_TABLE = re.compile(r"^\s*local\s+_M\s*=\s*\{")
RE_RETURN_M = re.compile(r"^\s*return\s+_M\s*$")
RE_RETURN_TABLE_START = re.compile(r"^\s*return\s*\{\s*$")
RE_TABLE_KV = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*.*[,}]\s*$")
RE_PLUGIN_NAME = re.compile(r"^\s*local\s+plugin_name\s*=\s*\"([^\"]+)\"\s*")
RE_M_NAME_FIELD = re.compile(r"^\s*name\s*=\s*\"([^\"]+)\"\s*[,}]\s*$")
RE_M_VERSION_FIELD = re.compile(r"^\s*version\s*=\s*([0-9][0-9.]*|\"[^\"]*\")\s*[,}]\s*$")
RE_M_PRIORITY_FIELD = re.compile(r"^\s*priority\s*=\s*([0-9]+)\s*[,}]\s*$")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APISIX_DIR = os.path.join(ROOT, "apisix")


class ModuleDoc:
    def __init__(self, name: str, path: str, kind: str) -> None:
        self.name = name
        self.path = path
        self.kind = kind  # 'plugin' or 'module'
        self.exports: List[str] = []  # keys in returned table literal
        self.functions: List[str] = []  # methods on _M
        # plugin-specific
        self.plugin_meta: Dict[str, str] = {}

    def to_markdown(self, lang: str = "en") -> str:
        rel_path = os.path.relpath(self.path, ROOT)
        title = f"Module {self.name}" if lang == "en" else f"模块 {self.name}"
        lines = [f"### {title}", "", f"- Path: `{rel_path}`"]
        if self.kind == "plugin":
            if lang == "en":
                lines.append("- Type: plugin")
            else:
                lines.append("- 类型: 插件")
            if self.plugin_meta:
                if lang == "en":
                    lines.append("- Metadata:")
                else:
                    lines.append("- 元信息:")
                for k in sorted(self.plugin_meta.keys()):
                    v = self.plugin_meta[k]
                    lines.append(f"  - {k}: {v}")
        if self.exports:
            if lang == "en":
                lines.append("- Exported fields (table return):")
            else:
                lines.append("- 导出字段（直接返回的表）:")
            for k in sorted(set(self.exports)):
                lines.append(f"  - `{k}`")
        if self.functions:
            if lang == "en":
                lines.append("- Functions:")
            else:
                lines.append("- 函数:")
            for f in sorted(set(self.functions)):
                lines.append(f"  - `{f}()`")
        lines.append("")
        return "\n".join(lines)


def discover_lua_files(base_dir: str) -> List[str]:
    paths: List[str] = []
    for root, _, files in os.walk(base_dir):
        for f in files:
            if f.endswith(".lua"):
                paths.append(os.path.join(root, f))
    return sorted(paths)


def module_name_from_path(path: str) -> str:
    rel = os.path.relpath(path, ROOT)
    if rel.startswith("apisix" + os.sep):
        rel = rel[len("apisix" + os.sep):]
    name = rel.replace(os.sep, ".")
    if name.endswith(".lua"):
        name = name[:-4]
    return "apisix." + name


def parse_table_literal(lines: List[str], start_index: int) -> Tuple[List[str], int]:
    keys: List[str] = []
    depth = 0
    i = start_index
    # We are at a line that starts with 'return {' or 'local _M = {'
    while i < len(lines):
        line = lines[i]
        depth += line.count("{")
        depth -= line.count("}")
        m = RE_TABLE_KV.match(line)
        if m:
            keys.append(m.group(1))
        i += 1
        if depth <= 0:
            break
    return keys, i


def analyze_file(path: str) -> Optional[ModuleDoc]:
    # Ignore Lua files that are not under apisix/
    if APISIX_DIR not in path:
        return None
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
    lines = content.splitlines()
    mod_name = module_name_from_path(path)
    kind = "plugin" if (os.sep + "plugins" + os.sep) in path and path.endswith(".lua") and os.path.dirname(path).endswith("plugins") else "module"
    doc = ModuleDoc(mod_name, path, kind)

    # Collect functions defined on _M
    for line in lines:
        a = RE_FUNCTION_DEF.match(line)
        if a:
            doc.functions.append(a.group(1))
            continue
        b = RE_FUNCTION_ASSIGNED.match(line)
        if b:
            doc.functions.append(b.group(1))

    # Collect exported fields from table literal returns
    for idx, line in enumerate(lines):
        if RE_RETURN_TABLE_START.match(line) or RE_LOCAL_M_TABLE.match(line):
            keys, _ = parse_table_literal(lines, idx)
            doc.exports.extend(keys)
            # Do not break; there might be multiple tables in the file, but this is sufficient
            # We don't want to parse nested tables; top-level only

    # Plugin metadata
    if doc.kind == "plugin":
        plugin_name = None
        for line in lines:
            m = RE_PLUGIN_NAME.match(line)
            if m:
                plugin_name = m.group(1)
                break
        # If not found via local plugin_name, try reading _M table literal
        # Find first local _M = { ... } block and extract name/version/priority
        name_in_M: Optional[str] = None
        version_in_M: Optional[str] = None
        priority_in_M: Optional[str] = None
        in_m_table = False
        depth = 0
        for line in lines:
            if RE_LOCAL_M_TABLE.match(line):
                in_m_table = True
                depth = 0
            if in_m_table:
                depth += line.count("{")
                depth -= line.count("}")
                m_name = RE_M_NAME_FIELD.match(line)
                if m_name:
                    name_in_M = m_name.group(1)
                m_ver = RE_M_VERSION_FIELD.match(line)
                if m_ver:
                    version_in_M = m_ver.group(1)
                m_pri = RE_M_PRIORITY_FIELD.match(line)
                if m_pri:
                    priority_in_M = m_pri.group(1)
                if depth <= 0:
                    in_m_table = False
        if plugin_name:
            doc.plugin_meta["name"] = plugin_name
        if name_in_M:
            doc.plugin_meta.setdefault("name", name_in_M)
        if version_in_M:
            doc.plugin_meta["version"] = version_in_M
        if priority_in_M:
            doc.plugin_meta["priority"] = priority_in_M

    return doc


def group_modules(mods: List[ModuleDoc]) -> Tuple[List[ModuleDoc], List[ModuleDoc]]:
    plugins: List[ModuleDoc] = []
    others: List[ModuleDoc] = []
    for m in mods:
        if m.kind == "plugin":
            plugins.append(m)
        else:
            others.append(m)
    return plugins, others


def render_markdown(mods: List[ModuleDoc], lang: str = "en") -> str:
    if lang == "en":
        title = "# Code Map"
        intro = (
            "This document is generated by utils/generate_code_docs.py.\n"
            "It provides an overview of the modules and their exported fields/functions."
        )
        plugin_header = "## Plugins"
        module_header = "## Core Modules"
    else:
        title = "# 代码结构地图"
        intro = (
            "本文档由 utils/generate_code_docs.py 脚本自动生成。\n"
            "用于概览模块及其导出字段/函数。"
        )
        plugin_header = "## 插件"
        module_header = "## 核心模块"

    plugins, others = group_modules(mods)
    parts: List[str] = [title, "", intro, "", plugin_header, ""]
    if plugins:
        for p in plugins:
            parts.append(p.to_markdown(lang))
    else:
        parts.append("(none)\n")
    parts.append(module_header)
    parts.append("")
    for m in others:
        parts.append(m.to_markdown(lang))
    return "\n".join(parts).rstrip() + "\n"


def main(argv: List[str]) -> int:
    base = APISIX_DIR
    lua_paths = discover_lua_files(base)
    modules: List[ModuleDoc] = []
    for p in lua_paths:
        # Skip test fixtures or non-module Lua files if any are present under apisix/
        doc = analyze_file(p)
        if doc:
            modules.append(doc)

    # Stable ordering: plugins first by name, then others by name
    modules.sort(key=lambda d: (0 if d.kind == "plugin" else 1, d.name))

    en_md = render_markdown(modules, lang="en")
    zh_md = render_markdown(modules, lang="zh")

    out_en = os.path.join(ROOT, "docs", "en", "latest", "code-map.md")
    out_zh = os.path.join(ROOT, "docs", "zh", "latest", "code-map.md")

    os.makedirs(os.path.dirname(out_en), exist_ok=True)
    os.makedirs(os.path.dirname(out_zh), exist_ok=True)

    with open(out_en, "w", encoding="utf-8") as f:
        f.write(en_md)
    with open(out_zh, "w", encoding="utf-8") as f:
        f.write(zh_md)

    print(f"Generated: {os.path.relpath(out_en, ROOT)}")
    print(f"Generated: {os.path.relpath(out_zh, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
