import test from 'node:test';
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {captionsAt} from '../componentes/legendas/index.js';

test('Whisper gera eventos compatíveis e SRT com milissegundos', () => {
  const result = execFileSync('python3', ['-B', '-c', `
from types import SimpleNamespace as Item
from transcrever import convert
import json
word = Item(word=" Dó", start=60, end=60.25)
segment = Item(text=" Dó maior ", start=59.9999, end=61, words=[word])
assert convert([]) == ({"cues": [], "words": []}, "")
print(json.dumps(convert([segment])))
`], {cwd:'componentes/legendas/variantes/whisper'});
  const [{cues, words}, srt] = JSON.parse(result);
  assert.deepEqual(captionsAt(cues,60), ['Dó maior']);
  assert.deepEqual(captionsAt(words,60.1), ['Dó']);
  assert.deepEqual(captionsAt(cues,61), []);
  assert.equal(srt,'1\n00:01:00,000 --> 00:01:01,000\nDó maior\n');
});
