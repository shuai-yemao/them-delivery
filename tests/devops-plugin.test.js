'use strict';

const { validateDescriptor } = require('../lib/contracts');
const plugin = require('../index').createDevopsPlugin();
const packageMetadata = require('../package.json');
const { validatePlugin } = require('../scripts/validate');
const hostManifests = [
  require('../.codex-plugin/plugin.json'),
  require('../.cursor-plugin/plugin.json')
];
const skillMap = require('../skill-map.json');

describe('DevOps plugin package contract', () => {
  test('exposes a valid descriptor and canonical source Skill IDs', () => {
    expect(validateDescriptor(plugin.descriptor).valid).toBe(true);
    expect(plugin.descriptor.id).toBe('mcu-workbench-devops');
    expect(plugin.sourceSkills).toEqual([
      'tools-build', 'tools-linker', 'tools-flash', 'tools-git', 'tools-release',
      'build-cmake', 'build-iar', 'build-idf', 'build-keil', 'build-makefile', 'build-platformio',
      'flash-idf', 'flash-jlink', 'flash-keil', 'flash-openocd', 'flash-platformio', 'embedded-build-flash-debug',
      'tools-debug', 'tools-observability', 'debug-gdb-openocd', 'debug-jlink', 'debug-platformio',
      'logic-analyzer', 'rtos-debug', 'serial-monitor', 'serial-shell', 'can-debug', 'modbus-debug', 'visa-debug', 'embed-ai-tool'
    ]);
  });

  test('keeps package and Codex/Cursor manifest identity aligned', () => {
    expect(packageMetadata.name).toBe('mcu-workbench-devops');
    expect(hostManifests).toHaveLength(2);
    for (const manifest of hostManifests) {
      expect(manifest.name).toBe('mcu-workbench-devops');
      expect(manifest.skills).toContain('./skills/');
    }
  });

  test('provides a passing standalone plugin validator', () => {
    expect(validatePlugin()).toMatchObject({ valid: true, skillCount: 30 });
  });

  test('registers local paths without monorepo catalog dependencies', () => {
    expect(skillMap.skills).toHaveLength(30);
    expect(skillMap.skills.every(({ path }) => path.startsWith('skills/'))).toBe(true);
    expect(skillMap.skills.map(({ id }) => id)).toEqual(plugin.sourceSkills);
    expect(require('fs').readFileSync(require('path').join(__dirname, '..', 'scripts', 'validate.js'), 'utf8'))
      .not.toMatch(/skills\/catalog|packages\/contracts/);
  });
});
