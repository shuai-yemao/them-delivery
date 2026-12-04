'use strict';

const { validateDescriptor } = require('./lib/contracts');
const descriptor = require('./descriptor.json');

const sourceSkills = [
  'git-repository-audit', 'git-branch-worktree', 'git-change-commit', 'git-integration', 'git-remote-sync', 'git-tags', 'git-recovery',
  'linker-layout-analysis', 'linker-script-authoring', 'linker-error-diagnosis',
  'release-ota-package', 'release-version-management', 'release-ota-architecture', 'release-ota-deployment', 'release-ota-recovery',
  'build-preflight', 'build-failure-diagnosis',
  'build-cmake', 'build-iar', 'build-idf', 'build-keil', 'build-makefile', 'build-platformio',
  'flash-preflight', 'flash-batch', 'flash-algorithm',
  'flash-idf', 'flash-jlink', 'flash-keil', 'flash-openocd', 'flash-platformio', 'embedded-build-flash-debug',
  'debug-triage', 'debug-evidence-diagnosis', 'runtime-log-integrity', 'runtime-task-tracing',
  'debug-gdb-openocd', 'debug-jlink', 'debug-platformio',
  'logic-analyzer', 'rtos-debug', 'serial-monitor', 'serial-shell', 'can-debug', 'modbus-debug', 'visa-debug', 'embed-ai-tool'
];

function createDevopsPlugin() {
  const checked = validateDescriptor(descriptor);
  if (!checked.valid) {
    throw new TypeError('DevOps descriptor is invalid: ' + checked.errors.join('; '));
  }
  return { descriptor, sourceSkills: [...sourceSkills] };
}

module.exports = { descriptor, createDevopsPlugin };
