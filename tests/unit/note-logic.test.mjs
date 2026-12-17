import { test } from 'node:test';
import assert from 'node:assert/strict';
import { cleanNote, isDrawing, noteSize, NOTE_MAX_TEXT, NOTE_MAX_DRAWING } from '../../assets/note-logic.js';

const PNG = 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==';

test('a written note is trimmed and clipped', () => {
  const note = cleanNote({ kind: 'text', text: `  ${'a'.repeat(200)}  `, contributor: '  Sam  ', submittedAt: 5 });
  assert.equal(note.kind, 'text');
  assert.equal(note.text.length, NOTE_MAX_TEXT);
  assert.equal(note.contributor, 'Sam');
  assert.equal(note.submittedAt, 5);
});

test('the name is optional', () => {
  assert.equal(cleanNote({ kind: 'text', text: 'Hi' }).contributor, '');
});

test('an empty written note is not pinned up', () => {
  assert.equal(cleanNote({ kind: 'text', text: '   ' }), null);
  assert.equal(cleanNote({ kind: 'text' }), null);
  assert.equal(cleanNote(null), null);
  assert.equal(cleanNote('hello'), null);
});

test('a drawing must be a plain base64 picture', () => {
  assert.ok(isDrawing(PNG));
  assert.ok(isDrawing(PNG.replace('image/png', 'image/webp')));
  assert.equal(cleanNote({ kind: 'drawing', drawing: PNG, contributor: 'Jo' }).drawing, PNG);
  for (const bad of [
    'javascript:alert(1)',
    'data:image/svg+xml;base64,PHN2Zz48L3N2Zz4=',
    'data:text/html;base64,PHNjcmlwdD4=',
    `${PNG}" onerror="alert(1)`,
    'https://example.com/cat.png',
    `data:image/png;base64,${'A'.repeat(NOTE_MAX_DRAWING)}`,
    42
  ]) {
    assert.equal(isDrawing(bad), false, String(bad).slice(0, 40));
    assert.equal(cleanNote({ kind: 'drawing', drawing: bad }), null);
  }
});

test('a drawing note keeps no stray text', () => {
  const note = cleanNote({ kind: 'drawing', drawing: PNG, text: '<b>hi</b>', extra: 'x' });
  assert.deepEqual(Object.keys(note).sort(), ['contributor', 'drawing', 'kind', 'submittedAt']);
});

test('short notes get bigger letters', () => {
  assert.equal(noteSize('Hello!'), 'big');
  assert.equal(noteSize('x'.repeat(50)), 'mid');
  assert.equal(noteSize('x'.repeat(120)), 'small');
});
