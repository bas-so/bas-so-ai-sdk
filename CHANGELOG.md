# Changelog

All notable changes to bas-so-ai-examples are documented here.

## [1.0.0] — 2026-05-27

### Added

- Initial release with full documentation and examples
- **Claude API example** — Complete integration with Anthropic SDK
  - Function calling setup
  - Tool execution loop
  - Error handling
  - npm setup and package.json
- **OpenAI example** — Complete integration with OpenAI API
  - GPT function calling
  - Tool execution loop
  - Command-line arguments
  - Python setup with pip requirements
- **cURL examples** — Raw HTTP requests
  - `register.sh` — Simple registration script
  - `test-flow.sh` — Complete flow with next steps
  - No dependencies required
- **Comprehensive documentation**
  - Main README with quick start
  - API Reference with all endpoints and responses
  - Integration Guide with step-by-step instructions
  - Example-specific READMEs for each integration
- **Example READMEs**
  - Claude API setup and usage
  - OpenAI setup and usage
  - cURL quick reference
- **Configuration files**
  - `.env.example` — Template for environment variables
  - `.gitignore` — Standard Node/Python ignores
  - `LICENSE` — MIT license
  - `CONTRIBUTING.md` — Contribution guidelines
- **Project files**
  - Structure optimized for multiple language examples
  - Clear separation of concerns
  - Easy to navigate and extend

### Features

- ✅ Register users from Claude conversations
- ✅ Register users from GPT conversations
- ✅ Direct registration via cURL
- ✅ Automatic username generation
- ✅ Password setup via email
- ✅ Rate limiting (5/IP/15min)
- ✅ Source tracking (claude/openai/gemini/other)
- ✅ Comprehensive error handling
- ✅ Ready-to-use code examples
- ✅ Production-ready documentation

### Documentation

- README.md — Overview and quick start
- docs/api-reference.md — Complete API documentation
- docs/integration-guide.md — Step-by-step integration
- examples/*/README.md — Example-specific guides
- CONTRIBUTING.md — Contribution guidelines
- CHANGELOG.md — This file

---

## Future Versions

### [1.1.0] (Planned)

- [ ] Gemini API example
- [ ] Hugging Face example
- [ ] Node.js SDK wrapper
- [ ] Python SDK wrapper
- [ ] Webhook notifications
- [ ] Batch registration script
- [ ] Environment variable validation
- [ ] Docker examples

### [1.2.0] (Planned)

- [ ] Next.js full application example
- [ ] React components for registration flow
- [ ] TypeScript strict mode
- [ ] Test suite
- [ ] E2E tests

### [2.0.0] (Future)

- [ ] Official Node.js SDK
- [ ] Official Python SDK
- [ ] Multiple auth methods
- [ ] Webhook support
- [ ] Analytics integration

---

## Versioning

This project follows [Semantic Versioning](https://semver.org/):

- **MAJOR** — Breaking changes
- **MINOR** — New features, backward compatible
- **PATCH** — Bug fixes, backward compatible

---

## Release Process

1. Create release branch: `release/v1.1.0`
2. Update version numbers
3. Update CHANGELOG.md
4. Create GitHub release
5. Merge back to main

---

## Support

For issues or questions about this project:

- 📖 Check the [README](./README.md)
- 📚 Read the [Integration Guide](./docs/integration-guide.md)
- 🐛 Search [existing issues](https://github.com/bas-so/bas-so-ai-examples/issues)
- 💬 Open a [discussion](https://github.com/bas-so/bas-so-ai-examples/discussions)
- ❓ Open a [new issue](https://github.com/bas-so/bas-so-ai-examples/issues/new)
