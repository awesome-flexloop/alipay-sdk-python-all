# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- `AlipayAsyncClient` asynchronous client based on `httpx2` with connection pooling and exponential backoff retry
- `AlipayModel` dataclass base class with universal serialization/deserialization
- 74+ unit tests and integration tests covering signature, encryption, HTTP, response parsing
- GitHub Actions CI with Python 3.8~3.12 matrix testing
- Code generation specification and tools for converting domain models to @dataclass
- Session summary documentation in `.docs/` directory
- E2E integration tests for async client (Mock Server)
- Code coverage check in CI

### Changed
- **BREAKING**: Minimum Python version requirement is now Python 3.8+ (no longer support Python 2.6/2.7)
- Migrated all domain model files from manual property models to @dataclass(AlipayModel)
- Migrated async client from `httpx` to `httpx2`
- Updated CI configuration with coverage check
- Improved HTTP retry and connection pooling

### Removed
- Python 2 compatibility code
- Manual property model boilerplate in domain models
