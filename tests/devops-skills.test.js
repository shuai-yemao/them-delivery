'use strict';

const fs = require('fs');
const path = require('path');

const pluginSkillsRoot = path.join(__dirname, '..', 'skills');
const canonicalSkills = ['git-repository-audit', 'git-branch-worktree', 'git-change-commit', 'git-integration', 'git-remote-sync', 'git-tags', 'git-recovery', 'linker-layout-analysis', 'linker-script-authoring', 'linker-error-diagnosis', 'release-ota-package', 'release-version-management', 'release-ota-architecture', 'release-ota-deployment', 'release-ota-recovery'];

describe('DevOps canonical Skill source inventory', () => {
  test.each(canonicalSkills)('%s has a canonical plugin-owned SKILL.md', (skillId) => {
    expect(fs.existsSync(path.join(pluginSkillsRoot, skillId, 'SKILL.md'))).toBe(true);
  });
});
