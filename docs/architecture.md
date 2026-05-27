# Architecture

## Planned Data Flow

SQL files -> dependency parser -> metadata store -> catalog output

## Tradeoffs

- Start with static analysis before adding a web app.
- Track tables and columns before trying column-level lineage.
- Keep the catalog generated from source files when possible.
