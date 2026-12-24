'use strict';

const fs = require('fs');
const path = require('path');

const pluginSkillsRoot = path.join(__dirname, '..', 'skills');
const canonicalSkills = ['linker-layout-analysis', 'linker-script-authoring', 'linker-error-diagnosis'];

describe('DevOps canonical Skill source inventory', () => {
  test.each(canonicalSkills)('%s has a canonical plugin-owned SKILL.md', (skillId) => {
    expect(fs.existsSync(path.join(pluginSkillsRoot, skillId, 'SKILL.md'))).toBe(true);
  });
});
