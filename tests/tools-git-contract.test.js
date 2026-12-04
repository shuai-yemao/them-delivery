'use strict';

const fs = require('node:fs');
const path = require('node:path');
const skillMap = require('../skill-map.json');

const ROOT = path.resolve(__dirname, '..');
const SKILL_ROOT = path.join(ROOT, 'skills', 'tools-git');

describe('THEM DevOps tools-git contract', () => {
  test('registers the Git Skill in this repository local map', () => {
    expect(skillMap.skills.filter((skill) => skill.id === 'tools-git')).toEqual([
      { id: 'tools-git', path: 'skills/tools-git' }
    ]);
    expect(fs.readFileSync(path.join(SKILL_ROOT, 'SKILL.md'), 'utf8')).toContain('name: tools-git');
  });

  test('links the focused Git references from its entry', () => {
    const content = fs.readFileSync(path.join(SKILL_ROOT, 'SKILL.md'), 'utf8');
    for (const file of ['git-safety-contract.md', 'git-lifecycle-workflow.md', 'git-embedded-handoff.md']) {
      expect(fs.existsSync(path.join(SKILL_ROOT, 'references', file))).toBe(true);
      expect(content).toContain('references/' + file);
    }
  });

  test('preserves safety, lifecycle, and handoff requirements', () => {
    const files = ['SKILL.md', 'references/git-safety-contract.md', 'references/git-lifecycle-workflow.md', 'references/git-embedded-handoff.md'];
    const content = files.map((file) => fs.readFileSync(path.join(SKILL_ROOT, file), 'utf8')).join('\n');
    for (const term of ['git add -A', '逐项确认', '未执行的高风险操作', '验证待补', 'tools-quality', 'build-preflight', 'tools-release']) {
      expect(content).toContain(term);
    }
    expect(content).toContain('本地里程碑提交；预授权');
    expect(content).toContain('不得扩展到未列出的文件');
  });
});
