# FreeAI Creator Toolkit

A free, beginner-friendly, open-source toolkit that helps independent creators plan content with AI — without requiring a paid AI subscription.

**Project status:** Early-stage starter project. Community adoption and usage metrics have not yet been established.

## Why this project?

Many independent creators have ideas but limited budgets for premium AI tools. This project collects reusable prompt templates and provides a small offline utility for turning a video idea into a structured content brief.

The toolkit does not call an AI service or require an API key. You can copy its prompts into any AI assistant you have access to, including free models.

## Features

- Generate a structured YouTube content brief from a video idea.
- Create a simple checklist for title, description, audience, and thumbnail planning.
- Reusable prompts for research, scripting, and repurposing.
- Works locally with Python 3.9+; no third-party packages required.

## Quick start

```bash
git clone https://github.com/YOUR-USERNAME/freeai-creator-toolkit.git
cd freeai-creator-toolkit
python -m freeai_creator_toolkit.cli "How to learn Python with free resources"
```

Or run directly:

```bash
python freeai_creator_toolkit/cli.py "Your video idea"
```

## Example output

The command creates a Markdown content brief with:
- Working title ideas
- Target audience
- Viewer problem and promise
- Research questions
- Suggested video structure
- Thumbnail direction
- Publishing checklist

The output is a planning scaffold, not AI-generated research. Review and verify all claims before publishing.

## Prompt library

See [`prompts/`](prompts/) for copy-and-adapt prompts that can be used with different AI models.

## Roadmap

- [x] Offline content-brief generator
- [x] Starter prompt library
- [x] Basic automated tests
- [ ] Add multilingual prompt examples
- [ ] Add a simple web interface
- [ ] Invite community feedback and contributions

## Contributing

Contributions are welcome. Start with [`CONTRIBUTING.md`](CONTRIBUTING.md), open an issue describing the change, and submit a pull request.

Please be respectful, keep changes focused, and do not include private API keys or personal data.

## Transparency

This is a new, independently maintained project. It currently has no verified download counts, dependent repositories, or external contributor statistics. Those numbers will only be reported if they become real and verifiable.

## License

MIT. See [`LICENSE`](LICENSE).
