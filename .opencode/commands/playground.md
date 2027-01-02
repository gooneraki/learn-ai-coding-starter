---
description: Start or reuse the Sloperator playground on a local port (default 8080).
---

Requested port: $ARGUMENTS

Use 8080 if the requested port is blank. Otherwise require a single decimal integer from 1 to 65535.

Current TCP listeners:

!`lsof -nP -iTCP -sTCP:LISTEN`

Check the listeners for an existing Sloperator playground on the requested port. If occupied, inspect the listener's process command and working directory to verify its identity. If it is this project's playground, return its URL. Otherwise report the port conflict. Do not stop or replace any process.

If the port is free, run `uv run playground/server.py <port>` from the project root in the background, replacing `<port>` with the validated port. Verify the playground responds before reporting `http://localhost:<port>`.
