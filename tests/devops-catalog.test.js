'use strict';

const fs = require('fs');
const path = require('path');
const { createDevopsPlugin } = require('../index');
const skillMap = require('../skill-map.json');
const sourceSkills = createDevopsPlugin().sourceSkills;

describe('THEM DevOps local Skill registration', () => {
  test('retains each plugin Skill ID as a local package path', () => {
    expect(skillMap.skills.map(({ id }) => id)).toEqual(sourceSkills);
    for (const skill of skillMap.skills) {
      expect(skill.path).toBe(`skills/${skill.id}`);
      expect(fs.existsSync(path.join(__dirname, '..', skill.path, 'SKILL.md'))).toBe(true);
    }
  });

  test('keeps legacy build and flash Skill IDs directly addressable', () => {
    expect(skillMap.skills.map(({ id }) => id)).toEqual(expect.arrayContaining([
      'build-cmake', 'flash-jlink', 'embedded-build-flash-debug', 'runtime-log-integrity', 'debug-triage', 'can-debug'
    ]));
  });
});
