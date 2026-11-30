# Release preparation

1. Confirm the release scope. Original starter code is MIT, copyright 2026 SpringWinter contributors.
2. Run `python3 validate.py` and all template tests/builds. Review dependency advisories and base images. Test both target CPU architectures before claiming support.
3. Verify each real deployment in a separately authorized disposable AWS account. Verify TLS, health, dependency access, application behavior, and cleanup. Record costs and service versions. Until then, label AWS execution unverified.
4. Export with `python3 package.py /tmp/springwinter-templates-0.1.0.zip`. Review the full archive for secrets and private sources. Confirm no `.env`, dependency directory, local certificate, or generated build output is included.
5. Enable private security reporting and configure the repository's required checks. Retain LICENSE and align VERSION with the collection release. Use the prepared workflow from `.github/workflows/validate.yml` at the public repository root.
6. Create an approved Semantic Versioning tag and release with the archive, checksum, validation evidence, limitations, and per-template source links. Do not imply an official partnership or guaranteed AWS cost.

Automation is prepared locally. Tags and releases are managed separately from AWS deployment. Never infer customer deployment from publication.
