# Infron for Claude Code

Four skills for building applications with [Infron](https://infron.ai/). They help your coding agent choose an API, write integration code and diagnose failed requests. Installation needs no API key and leaves your agent's model provider unchanged.

## Install

Register the [Claude Code marketplace](https://code.claude.com/docs/en/plugin-marketplaces) from your terminal. If a marketplace named `infron` already exists, verify its source before adding it.

```sh
claude plugin marketplace add InfronAI/infron-claude-code-plugin
claude plugin install infron@infron
claude plugin list
```

Start a new Claude Code session. Use the plugin namespace to invoke a skill directly.

```text
/infron:infron-onboard Which skill handles embeddings? Answer without reading keys or making requests.
```

Expect `infron-llm`. The other commands are `/infron:infron-llm`, `/infron:infron-media` and `/infron:infron-search`. The plugin contains only skills. Check for older project-local copies if you see duplicate guidance.

### Update or remove

Run `claude plugin marketplace update infron` followed by `claude plugin update infron@infron`. Restart the session to pick up updates. To remove the plugin, use `claude plugin uninstall infron@infron`. You can then remove the catalog with `claude plugin marketplace remove infron`.

## Choose a skill

| Skill | Try asking |
| --- | --- |
| `infron-onboard` | Which Infron endpoint fits my model, and how should this service handle a 429? |
| `infron-llm` | Add Responses streaming and a test for a stream that ends early. |
| `infron-media` | Resume an Infron video job by task ID. Never submit the job twice. |
| `infron-search` | Extract these URLs with Tavily and report which pages failed. |

## Make a live request

Only live authenticated calls need an Infron key. Create one for the intended team in [API Keys](https://infron.ai/dashboard/apiKeys). Configure `INFRON_API_KEY` in your server environment or secret manager. Keep the value out of chat, client-side code, logs and Git.

Check the exact model and task suffix in [Models](https://infron.ai/models), then review pricing and [billing](https://infron.ai/dashboard/credits). Live requests can cost credits. A public model listing does not guarantee access for your key.

## Development

Run the offline checks with Python 3.10 or later from the repository root.

```sh
python3 -m unittest discover -s tests -v
```

Use the [Infron API guides](https://infron.ai/docs/overview/connect-an-agent-to-infron) and [documentation index](https://infronai.gitbook.io/docs/llms.txt) when updating examples. The tests check packaged files and request shapes offline. They do not verify live availability.

Validate the marketplace and the plugin independently, or launch a development session from this checkout.

```sh
claude plugin validate .
claude plugin validate ./plugins/infron
claude --plugin-dir ./plugins/infron
```

The four skills come from [Infron for Codex 0.2.0](https://github.com/InfronAI/infron-codex-plugin/tree/afaac8106820d5cca10297ae17649d5b9ceb8dab/plugins/infron/skills). This package includes its own copies so installation works independently.

[MIT License](LICENSE)
