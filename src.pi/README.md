# Pi

The [consolidated exploration](pi/exploration.md) follows Pi from the terminal agent to the Roam server and desktop apps. Start with a question.

- [Where do the server, worker, tools and model run?](pi/markdown/16-deployment.md)
- [How does Chord keep an open page in sync?](pi/markdown/12-chord.md)
- [Which parts of the CLI and its evaluations apply to Roam?](pi/markdown/13-cli-evals.md)
- [Which machine connects to an MCP server?](pi/markdown/14-env-mcp.md)
- [How can I trace a slow model turn?](pi/markdown/15-models-telemetry.md)
- [What survives if an agent process dies?](pi/markdown/07-durable-internals.md)
- [Does Roam fetch the entire conversation?](pi/markdown/04-roam.md)
- [Where does an app or widget execute?](pi/markdown/08-views.md)
- [How does a product get a shareable URL?](pi/markdown/09-sharing.md)
- [Whose permissions govern a tool call?](pi/markdown/10-access.md)
- [Where are the original Durable topics covered?](pi/markdown/11-runtime.md)

Run `python3 src.pi/build.py` from the explorations repository to rebuild the HTML from the checked-in Markdown. The source checkout is only needed to refresh the [inventory](pi/markdown/06-inventory.md).
