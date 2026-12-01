// Didongyi cast: an inventor, an emperor, a mocking minister, two courtiers
// and a messenger, in an ancient Chinese court hall. All content is original.
const ink = { acted: true, hairStyle: 'bun', outfit: 'trench' };

export const cast = {
  hero:     { ...ink, headScale: .94, hair: '#2e2620', top: '#2f5d5a', shirt: '#e8dcc0', trim: '#c9a44e', shoes: '#33291f' },
  emperor:  { ...ink, headScale: .96, hair: '#1f1a16', top: '#b8862f', shirt: '#f3e6c8', trim: '#8e2f26', sash: '#8e2f26', shoes: '#3a2a18' },
  minister: { ...ink, headScale: .93, hair: '#3a3230', top: '#5d3a6e', shirt: '#e5d9c3', trim: '#c9a44e', shoes: '#2c2226' },
  court1:   { ...ink, headScale: .91, hair: '#443a30', top: '#4a4f6e', shirt: '#ddd2ba', shoes: '#2c2622' },
  court2:   { ...ink, headScale: .90, hair: '#38302a', top: '#6e4a3a', shirt: '#e0d4bc', shoes: '#2c2622' },
  messenger:{ acted: true, hairStyle: 'hair', outfit: 'tee', headScale: .92, hair: '#2a2118', top: '#8a7a5c', pants: '#4c4438', shoes: '#33291f' },
};

const key = (at, expr, channels = {}) => ({ at, expr, ...channels });
const bank = (acting, options = {}) => ({ steps: 25, acting, ...options });

export const banks = {
  hero: {
    present: bank([
      key(0, 'think', { look: -.62, turn: -.35, R: 'point', L: 'hang', headTilt: -3 }),
      key(.35, 'smile', { look: -.48, turn: -.28, R: 'holdUp', talk: .5, headTilt: 2 }),
      key(.7, 'smile', { look: -.55, R: 'point', talk: .3, headTilt: -2 }),
      key(1, 'smile', { look: -.5, R: 'hold', headTilt: 0 }),
    ]),
    calm: bank([
      key(0, 'smile', { look: .3, R: 'hang', L: 'hang', headTilt: 2 }),
      key(.5, 'smile', { look: .42, headTilt: 3 }),
      key(1, 'smile', { look: .3, headTilt: 2 }),
    ]),
    shock: bank([
      key(0, 'shock', { look: -.7, R: 'mouth', headDrop: -10, brow: 4 }),
      key(.5, 'shock', { look: -.62, headDrop: -6 }),
      key(1, 'think', { look: -.6, headDrop: -2 }),
    ]),
    laugh: bank([
      key(0, 'grin', { look: -.4, R: 'thumb', talk: .3, headTilt: -6 }),
      key(.5, 'laugh', { look: -.45, closure: .5, headTilt: -9, talk: 0 }),
      key(1, 'grin', { look: -.4, headTilt: -4 }),
    ]),
    gaze: bank([
      key(0, 'think', { look: .88, lookY: .08, turn: .4, R: 'hang', L: 'hang', headTilt: 3 }),
      key(.6, 'stern', { look: .9, lookY: .05, headTilt: 2, brow: 3 }),
      key(1, 'stern', { look: .88, headTilt: 2 }),
    ]),
    smile: bank([
      key(0, 'smile', { look: -.2, R: 'hang', L: 'hang', headTilt: 2 }),
      key(1, 'beam', { look: -.15, headTilt: 3 }),
    ]),
    walk: bank([
      key(0, 'think', { look: .6, R: 'hang', L: 'hold' }),
      key(.5, 'think', { look: .65, R: 'hold', L: 'hang' }),
      key(1, 'think', { look: .6, R: 'hang', L: 'hold' }),
    ], { walk: true, plantedWalk: 172 }),
  },
  emperor: {
    stern: bank([
      key(0, 'stern', { look: .55, turn: .3, L: 'cross', R: 'hold', headTilt: 3, brow: 3 }),
      key(.5, 'stern', { look: .62, headTilt: 4 }),
      key(1, 'stern', { look: .55, headTilt: 3 }),
    ]),
    shock: bank([
      key(0, 'shock', { look: .4, R: 'mouth', headDrop: -12, brow: 5 }),
      key(.5, 'shock', { look: .45, headDrop: -7 }),
      key(1, 'think', { look: .42, headDrop: -3 }),
    ]),
    rise: bank([
      key(0, 'think', { look: .35, lookY: .3, R: 'hold', headDrop: 5 }),
      key(.5, 'stern', { look: .3, lookY: .1, headDrop: 0, brow: 2 }),
      key(1, 'stern', { look: .3, headTilt: 2 }),
    ]),
    walk: bank([
      key(0, 'stern', { look: .5, R: 'hang', L: 'hold', brow: 2 }),
      key(.5, 'stern', { look: .55, R: 'hold', L: 'hang' }),
      key(1, 'stern', { look: .5, R: 'hang', L: 'hold' }),
    ], { walk: true, plantedWalk: 170 }),
  },
  minister: {
    calm: bank([
      key(0, 'smirk', { look: .6, turn: .3, R: 'hip', L: 'hip', headTilt: -3 }),
      key(1, 'smirk', { look: .65, headTilt: -2 }),
    ]),
    laugh: bank([
      key(0, 'grin', { look: .55, R: 'thumb', talk: .35, headTilt: -6 }),
      key(.45, 'laugh', { look: .6, closure: .55, headTilt: -11, headDrop: -5, talk: 0 }),
      key(1, 'grin', { look: .55, headTilt: -5 }),
    ]),
    mock: bank([
      key(0, 'smirk', { look: .78, turn: .4, R: 'point', talk: .62, headTilt: -6, brow: 5 }),
      key(.5, 'smugsmile', { look: .82, R: 'point', talk: .4, headTilt: -8, closure: .25 }),
      key(1, 'smirk', { look: .75, R: 'holdUp', talk: 0, headTilt: -4 }),
    ]),
    shock: bank([
      key(0, 'shock', { look: .3, R: 'mouth', headDrop: -11, brow: 5 }),
      key(.5, 'shock', { look: .35, headDrop: -6 }),
      key(1, 'nervous', { look: .3, headDrop: -2 }),
    ]),
  },
  court1: {
    laugh: bank([
      key(0, 'grin', { look: .5, R: 'holdUp', talk: .3, headTilt: -5 }),
      key(.5, 'laugh', { look: .55, closure: .5, headTilt: -8, talk: 0 }),
      key(1, 'grin', { look: .5, headTilt: -3 }),
    ]),
    shock: bank([
      key(0, 'shock', { look: .35, R: 'mouth', headDrop: -10, brow: 4 }),
      key(1, 'nervous', { look: .3, headDrop: -3 }),
    ]),
    calm: bank([
      key(0, 'think', { look: .5, R: 'hang', L: 'hang', headTilt: 2 }),
      key(1, 'think', { look: .55, headTilt: 2 }),
    ]),
  },
  court2: {
    laugh: bank([
      key(0, 'grin', { look: -.5, L: 'holdUp', talk: .3, headTilt: -5 }),
      key(.5, 'laugh', { look: -.55, closure: .5, headTilt: -9, talk: 0 }),
      key(1, 'grin', { look: -.5, headTilt: -3 }),
    ]),
    shock: bank([
      key(0, 'shock', { look: -.35, L: 'mouth', headDrop: -10, brow: 4 }),
      key(1, 'nervous', { look: -.3, headDrop: -3 }),
    ]),
    calm: bank([
      key(0, 'think', { look: -.5, R: 'hang', L: 'hang', headTilt: 2 }),
      key(1, 'think', { look: -.55, headTilt: 2 }),
    ]),
  },
  messenger: {
    walk: bank([
      key(0, 'nervous', { look: -.6, R: 'hold', L: 'hang', headTilt: -3 }),
      key(.5, 'nervous', { look: -.65, R: 'hang', L: 'hold' }),
      key(1, 'nervous', { look: -.6, R: 'hold', L: 'hang' }),
    ], { walk: true, plantedWalk: 176 }),
    report: bank([
      key(0, 'nervous', { look: -.5, lookY: .55, R: 'staff', L: 'hold', headDrop: 16, brow: 4 }),
      key(.5, 'nervous', { look: -.45, lookY: .4, R: 'staff', headDrop: 12, talk: .5 }),
      key(1, 'nervous', { look: -.5, lookY: .5, R: 'staff', headDrop: 15 }),
    ]),
  },
};
