// Offline NIP-01 fixture only; no event signatures, network, or authorization.
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
const fixture = JSON.parse(readFileSync(new URL('../research/architecture/canonical_utf8_fixture.json', import.meta.url), 'utf8'));
const result = Object.fromEntries(fixture.cases.map(({id,event:e}) => {
  const serial = Buffer.from(JSON.stringify([0,e.pubkey,e.created_at,e.kind,e.tags,e.content]), 'utf8');
  return [id, {hex: serial.toString('hex'), sha256: createHash('sha256').update(serial).digest('hex')}];
}));
console.log(JSON.stringify(result));
