# mb-audit

Audit a Micro.blog site against one or more BAR backup files. The BAR is the source of truth; the live site is verified to still contain everything the backup says it should.

See `AGENTS.md` for the design and `docs/bar-format.md` for the BAR file format reference.

## Quick start

```bash
# Install (uv is one option; pip works too)
uv sync --locked

# Inspect a BAR
uv run --locked mb-audit inspect backups/your-backup.bar

# Verify a live site against a BAR (needs a Micro.blog app token in MICROBLOG_TOKEN)
uv run --locked mb-audit verify --bar backups/your-backup.bar --site https://example.com

# Verify the BAR's media files the same way
uv run --locked mb-audit verify-media --bar backups/your-backup.bar
```

`diff`, `repair`, `report` and `history` are listed by `--help` but not built yet. Nothing here writes to micro.blog.
