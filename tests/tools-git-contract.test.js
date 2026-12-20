'use strict';

const fs = require('node:fs');
const path = require('node:path');
const skillMap = require('../skill-map.json');

const ROOT = path.resolve(__dirname, '..');
const SKILL_ROOT = path.join(ROOT, 'skills');
const gitSkills = ['git-repository-audit', 'git-branch-worktree', 'git-change-commit', 'git-integration', 'git-remote-sync', 'git-tags', 'git-recovery'];

describe('THEM DevOps focused Git contracts', () => {
  test('registers each focused Git Skill in the local map', () => {
    for (const id of gitSkills) {
      expect(skillMap.skills).toContainEqual({ id, path: `skills/${id}` });
      expect(fs.readFileSync(path.join(SKILL_ROOT, id, 'SKILL.md'), 'utf8')).toContain(`name: ${id}`);
      expect(fs.existsSync(path.join(SKILL_ROOT, id, 'agents', 'openai.yaml'))).toBe(true);
      expect(fs.existsSync(path.join(SKILL_ROOT, id, 'references', 'usage.md'))).toBe(true);
      expect(fs.existsSync(path.join(SKILL_ROOT, id, 'scripts'))).toBe(true);
    }
  });

  test('preserves the Git safety contract on write-capable responsibilities', () => {
    for (const id of ['git-change-commit', 'git-integration', 'git-remote-sync', 'git-recovery', 'git-tags', 'git-branch-worktree']) {
      const usage = fs.readFileSync(path.join(SKILL_ROOT, id, 'references', 'usage.md'), 'utf8');
      const contract = fs.readFileSync(path.join(SKILL_ROOT, id, 'references', 'git-safety-contract.md'), 'utf8');
      expect(usage).toContain('逐项确认');
      expect(contract).toContain('git add -A');
      expect(contract).toContain('不得扩展到未列出的文件');
    }
    const handoff = fs.readFileSync(path.join(SKILL_ROOT, 'git-repository-audit', 'references', 'git-embedded-handoff.md'), 'utf8');
    expect(handoff).toContain('embedded-coding-standard');
    expect(handoff).toContain('static-analysis');
    expect(handoff).not.toContain('tools-quality');
    expect(handoff).toContain('build-preflight');
  });
});
