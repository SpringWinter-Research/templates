import {test} from 'node:test';
import assert from 'node:assert/strict';
import {apiUrl} from './src/config.mjs';
test('uses configured backend origin', () => assert.equal(apiUrl('https://api.example.com'), 'https://api.example.com/api/message'));
