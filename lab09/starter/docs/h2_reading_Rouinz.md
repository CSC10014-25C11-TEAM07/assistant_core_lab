# Lab 09 H2 — Reflection (Rouinz)

The project follows Twelve-Factor V by building dependencies and application code into the API image, then supplying environment-specific settings through Compose at runtime. Keeping `.env` out of the Docker build context while loading it with `env_file` means the same image can run with external configuration instead of embedding secrets.

## Sources

- [Twelve-Factor App, V. Build, release, run](https://12factor.net/build-release-run)
- [Docker Get Started](https://docs.docker.com/get-started/)
- [GitHub Actions Quickstart](https://docs.github.com/en/actions/get-started/quickstart)
