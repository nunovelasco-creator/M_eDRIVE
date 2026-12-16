'use strict';
const assert = require('assert');
const { correctedPercent: c } = require('../apps/edrive/m-offset');
assert.strictEqual(c(77, 8),85); assert.strictEqual(c(85,-5),80); assert.strictEqual(c(95,20),100); assert.strictEqual(c(5,-20),0); assert.strictEqual(c(null,8),null); assert.strictEqual(c(undefined,8),undefined); assert.strictEqual(c(105,0),105); assert.strictEqual(c(77,undefined),77); assert.strictEqual(c(50,100),70); assert.strictEqual(c(50,-100),30); assert.strictEqual(c(50,NaN),50); console.log('Offset unit tests PASS');
