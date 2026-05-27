# Contributing

Thank you for being interested in contributing to bas-so-ai-examples!

## How to Contribute

### Reporting Bugs

Found a bug? Please open an [issue](https://github.com/bas-so/bas-so-ai-examples/issues) with:

- Clear title and description
- Steps to reproduce
- Expected vs actual behavior
- Environment (OS, Node/Python version, API version)

### Suggesting Improvements

Have an idea? Open a [discussion](https://github.com/bas-so/bas-so-ai-examples/discussions) or issue with:

- Detailed description
- Why it would be useful
- Possible implementation approach

### Adding New Examples

Want to add an example for a new LLM or framework?

1. **Fork** the repository
2. **Create a branch**: `git checkout -b add-gemini-example`
3. **Add your example**:
   - Create a new directory under `examples/`
   - Include source code, README, and requirements file
   - Test it works end-to-end
4. **Update main README** with link to new example
5. **Submit a PR** with description

Example structure:

```
examples/gemini-example/
├── README.md
├── register_user.py
├── requirements.txt
└── .env.example
```

### Documentation Improvements

See something unclear in the docs? Please:

1. Fix it directly (typos, grammar, clarity)
2. Add examples or clarifications
3. Submit a PR

### Code Style

- **JavaScript**: Use Prettier formatting
- **Python**: Follow PEP 8
- **Bash**: Keep scripts simple and well-commented
- Use meaningful variable names
- Add comments for complex logic

### Commit Messages

Format:

```
Type: Brief description

Longer explanation if needed.
```

Types:
- `feat:` New example or feature
- `fix:` Bug fix
- `docs:` Documentation
- `refactor:` Code cleanup
- `test:` Tests

Example:

```
feat: Add Gemini API integration example

Added complete example showing how to use Google's Gemini model
with bas.so registration via function calling. Includes:
- register_user.py with full tool handling
- requirements.txt with dependencies
- README with setup and usage instructions
```

### Pull Request Process

1. **Update docs** — If adding new example, update main README
2. **Test thoroughly** — Run your code with real API
3. **Keep it focused** — One feature per PR
4. **Write clear description** — Explain what and why
5. **Be patient** — We review when we can

### Code Review

We use a friendly, collaborative review process:

- All feedback is about the code, not the person
- We ask questions rather than demand changes
- We acknowledge effort and point out what's good
- We explain "why" for any suggestions

## Development Setup

### JavaScript Examples

```bash
cd examples/claude-api
npm install
npm run dev
```

### Python Examples

```bash
cd examples/openai
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python register_user.py
```

### Testing

Before submitting:

1. Test with real API (not mock)
2. Handle all error cases
3. Test with different inputs
4. Verify documentation is accurate

## Questions?

- 💬 Use [GitHub Discussions](https://github.com/bas-so/bas-so-ai-examples/discussions)
- 🐛 Open an [Issue](https://github.com/bas-so/bas-so-ai-examples/issues) for bugs
- 📚 Check [Documentation](./docs/) first

## Code of Conduct

Be respectful. We welcome all contributors regardless of:

- Experience level
- Background or identity
- Technical preferences

No harassment, discrimination, or unethical behavior.

---

Thank you for contributing! 🚀
