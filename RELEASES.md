# Release policy

Use semantic versioning: major for breaking changes, minor for compatible features, patch for fixes. Release only from main after required CI passes, upgrade instructions are reviewed and relevant isolated deployment tests succeed. Include changes, known limitations, migration and rollback guidance. Preserve named volumes during upgrades. Never claim a published release until a GitHub release exists. Backup automation remains opt-in pending recovery validation.
