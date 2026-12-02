# Lab 9 — Architecture

![Architecture](architecture-map.svg)

The browser sends HTTPS requests to one backend. The backend checks access and uses PostgreSQL. Identity, planning, and reporting are internal modules, not separate services.

- [ADR-001](adr/001-modular-monolith.md): one modular backend keeps deployment simple.
- [ADR-002](adr/002-postgresql.md): one database keeps related updates atomic.

[Editable draw.io map](architecture-map.drawio) · [Requirements](../lab3/task3.md)
