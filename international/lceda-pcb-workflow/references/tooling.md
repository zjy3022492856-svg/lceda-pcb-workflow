# Tool availability and evidence

The prior Chinese version was documented on Windows with LCEDA Pro 4.1.100 in semi-offline mode. No equivalent run of the English package or Agensi-hosted agent has yet been performed. Check the actual host and installed version before making claims.

- Use only the LCEDA connector or locally installed CLI already authorized by the user. Check its native help and version and confirm that the editor and target document are visible. If a capability is absent, stop that action and offer a manual handoff; do not install dependencies or request secrets.
- An operation acknowledgement, a saved artifact, a native check record, and a human inspection are distinct evidence. Record the project/document identifier, version, timestamp, and check configuration with each result. If an action times out, inspect current state before any authorized retry.
- A stale result, incomplete result, unavailable document, or missing check settings is not a passing check.
- Do not export private content or send it outside the authorized project. Do not change account, global machine settings, or permission settings.
- Consult the [official LCEDA Pro CLI documentation](https://prodocs.lceda.cn/cn/api/guide/cli.html) and the user's installed documentation for exact commands. Neither this package nor a marketplace approval establishes tool compatibility.

## Known pitfalls from the prior documented workflow

- For the installed desktop CLI, the official guide describes `lceda-pro doctor` as a connection check. With the editor open, inspect the actual connection field rather than relying on a successful wrapper response. This does not establish that a specific document is actionable.
- Different editor versions and working modes can produce different responses. If an editor returns an empty object list during a document transition, do not treat it as proof that a design is empty. Verify the intended document and read it again once the editor is ready.
- In the native UI, the prior workflow recorded electrical-check warnings and PCB DRC items separately. Preserve the raw report and distinguish a check performed on this revision from a retrieved prior result. Export success does not establish that an export opens or contains the intended content.

## Capability decision

The linked guide describes bundled CLI access from Pro desktop V4.1.70 onward and excludes browser sessions from the described bridge workflow. It also describes an MCP server mode. Check the installed build's own help, OS, mode, host tool exposure and permissions independently. A documented option does not mean an MCP session exists. Do not start a server or change settings.

For an already authorized CLI, record the observed CLI and editor versions and doctor output. Even with `ok=true`, `value.connected=false` means disconnected. Stop on unknown or incompatible bridge state. For an existing connector require an equivalent live read-only capability check. In either case verify document identity and revision through an authorized readback before relying on any result. If unavailable, list native operations as NOT RUN. Review supplied reports separately as historical evidence. If an attempted operation times out and completion is unknown, use UNVERIFIED and preserve the error.
