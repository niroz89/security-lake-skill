# CLAUDE.md - Contributor Guide

> **For End Users:** This skill is designed for use in Claude Code.
>
> **This file** is for contributors and maintainers only.

## Repository Structure

```
security-lake-skill/
├── SKILL.md                         (~103 lines, ~1,275 tokens)
├── references/
│   ├── ocsf-aws-v1_1_0-mapping.md   (~108 lines, ~890 tokens)
│   ├── query-patterns.md            (~155 lines, ~1,174 tokens)
│   └── table-schemas.md             (~208 lines, ~3,955 tokens)
└── CLAUDE.md                        (this file)

Total: ~7,294 tokens (progressive disclosure architecture)
```

## Token Budget

| File                           | Lines | Tokens | When Loaded              |
| ------------------------------ | ----- | ------ | ------------------------ |
| **Frontmatter**                | ~10   | ~100   | Always (skill discovery) |
| **SKILL.md body**              | ~103  | ~1,275 | On skill activation      |
| **ocsf-aws-v1_1_0-mapping.md** | ~108  | ~890   | As needed by Claude      |
| **query-patterns.md**          | ~155  | ~1,174 | As needed by Claude      |
| **table-schemas.md**           | ~208  | ~3,955 | Selective sections only  |

**Architecture:** Progressive disclosure minimizes token usage. Claude only loads the SKILL.md body (~1,275 tokens) on activation, then selectively loads reference files as needed for specific queries.

## Content Guidelines

### SKILL.md (Core Instructions)

- **Target:** <150 lines, <2K tokens
- **Contains:** Workflow, output patterns, source guidance, performance rules
- **Update when:** AWS Security Lake v3 releases, OCSF schema changes, new sources added

### Reference Files

- **ocsf-aws-v1_1_0-mapping.md:** AWS→OCSF field mappings for query construction
- **query-patterns.md:** Source-specific templates, IOC pivots, performance checklists
- **table-schemas.md:** Real table schema samples (1 row per table for field validation)

### When to Update

✅ **Update when:**

- New AWS Security Lake sources added (current: 8 sources)
- OCSF schema version changes (current: v1.1.0)
- New query patterns emerge from real usage
- Field mapping errors discovered

❌ **Don't update for:**

- Minor AWS console UI changes
- Athena SQL syntax that Claude already knows
- Personal query preferences without validation

## Distribution & Installation

### Installation

```bash
# Clone to Claude skills directory
git clone https://github.com/YOUR_USERNAME/security-lake-skill ~/.claude/skills/security-lake-skill
```

### Creating Releases

Releases are automated when pushing tags:

```bash
git tag -a v1.0.0 -m "Initial release"
git push origin v1.0.0
```

GitHub Actions will automatically package and create a release with the .skill file.

## Quality Standards

- [ ] All AWS→OCSF field mappings are accurate
- [ ] Table schema samples contain real OCSF v1.1.0 structure
- [ ] Partition guidance enforces time_dt + region + accountid
- [ ] Query patterns validated against real Security Lake tables
