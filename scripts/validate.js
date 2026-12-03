'use strict';

const fs = require('fs');
const path = require('path');
const { validateManifests } = require('./validate-manifests');
const pluginRoot = path.resolve(__dirname, '..');
const SKILL_MAP = JSON.parse(fs.readFileSync(path.join(pluginRoot, 'skill-map.json'), 'utf8'));

function validatePlugin() {
  const errors = [...validateManifests().errors];
  const skills = Array.isArray(SKILL_MAP.skills) ? SKILL_MAP.skills : [];
  if (SKILL_MAP.plugin !== 'mcu-workbench-devops') errors.push('skill-map.json: plugin ID mismatch');
  if (skills.length !== 30) errors.push(`expected 30 registered Skills, found ${skills.length}`);
  const ids = new Set();
  for (const skill of skills) {
    if (!skill || typeof skill.id !== 'string' || ids.has(skill.id)) {
      errors.push(`invalid or duplicate Skill entry: ${skill && skill.id}`);
      continue;
    }
    ids.add(skill.id);
    const skillPath = path.resolve(pluginRoot, skill.path || '');
    const relative = path.relative(pluginRoot, skillPath);
    if (relative.startsWith('..') || path.isAbsolute(relative)) {
      errors.push(`Skill path escapes the plugin: ${skill.path}`);
      continue;
    }
    if (!fs.existsSync(path.join(skillPath, 'SKILL.md'))) errors.push(`missing plugin Skill: ${skill.id}`);
  }
  if (errors.length) return { valid: false, errors };
  return { valid: true, skillCount: skills.length };
}

if (require.main === module) {
  const result = validatePlugin();
  if (!result.valid) {
    console.error(result.errors.join('\n'));
    process.exitCode = 1;
  } else console.log(`THEM DevOps validation passed: ${result.skillCount} Skills`);
}

module.exports = { validatePlugin };
