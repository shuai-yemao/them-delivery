'use strict';

const { validateDescriptor } = require('./lib/contracts');
const descriptor = require('./descriptor.json');

const sourceSkills = [
  'tools-build', 'tools-linker', 'tools-flash', 'tools-git', 'tools-release',
  'build-cmake', 'build-iar', 'build-idf', 'build-keil', 'build-makefile', 'build-platformio',
  'flash-idf', 'flash-jlink', 'flash-keil', 'flash-openocd', 'flash-platformio', 'embedded-build-flash-debug',
  'tools-debug', 'tools-observability', 'debug-gdb-openocd', 'debug-jlink', 'debug-platformio',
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
