#!/usr/bin/env python3
"""
authority_gate.py - which of a tool's functions may the running agent call?

An implementation's proxy asks this before offering or running a function. A function's authority identifier is its
name with hyphens (crm_create_lead -> crm-create-lead). It is allowed when a node on the agent's chain that leads to
this tool (agent, role, skill, the tool) names it in authority.decides, and no such node names it in never or
escalates. Nothing here knows an agent, a role or a product. Needs pyyaml.
"""
import re
from pathlib import Path

import yaml


def front(path):
    """The frontmatter of a node file, or {} when it is missing."""
    try:
        text = Path(path).read_text(encoding="utf-8").replace("\r\n", "\n")
    except OSError:
        return {}
    block = re.match(r"---\n(.*?)\n---", text, re.S)
    return (yaml.safe_load(block.group(1)) or {}) if block else {}


def _below(path, node, root, *fields):
    """The node files a node's edges point to."""
    for field in fields:
        for ref in node.get(field) or []:
            target = (path.parent / ref).resolve()
            yield target if target.suffix == ".md" else target / root


def chain(oaa_dir, tool_dir, agent):
    """The frontmatter of every node on the agent's chain, or [] when no skill on it reaches the tool."""
    if not re.fullmatch(r"[a-z0-9-]+", agent or ""):
        return []
    oaa_dir, tool = Path(oaa_dir).resolve(), (Path(tool_dir) / "TOOL.md").resolve()
    top = oaa_dir / "agents" / agent / "AGENT.md"
    nodes, reaches = [front(top)], False
    for role in _below(top, nodes[0], "ROLE.md", "fills", "requires"):
        role_node = front(role)
        nodes.append(role_node)
        for skill in _below(role, role_node, "SKILL.md", "requires"):
            skill_node = front(skill)
            nodes.append(skill_node)
            reaches = reaches or tool in _below(skill, skill_node, "TOOL.md", "allowed-tools", "requires")
    return nodes + [front(tool)] if reaches else []


def allowed(oaa_dir, tool_dir, agent, functions):
    """The subset of `functions` the agent may call, in their given order."""
    said = {"decides": set(), "never": set(), "escalates": set()}
    for node in chain(oaa_dir, tool_dir, agent):
        for field, found in said.items():
            found.update((node.get("authority") or {}).get(field) or [])
    mine = said["decides"] - said["never"] - said["escalates"]
    return tuple(f for f in functions if f.replace("_", "-") in mine)
