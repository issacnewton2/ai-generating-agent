# AI Generating Agent

A small Python AI agent that turns a one-line request into written content, such as blog posts, emails or captions.

## How it works

1. **Plan:** writes a short outline.
2. **Write:** drafts the content.
3. **Review:** checks and improves the draft, up to two rounds.

## How to run

You need Python 3 and a Google Gemini API key (there is a free tier).

1. `pip install -r requirements.txt`
2. `export GEMINI_API_KEY="your-key-here"`
3. `python agent.py "your request"`

## Example

`python agent.py "Write a short blog post about learning to code"`

The post is printed and saved to `output.md`.

## Status

This is a new project.

## License

MIT
