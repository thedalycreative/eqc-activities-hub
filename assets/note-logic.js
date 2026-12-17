// Rules for 📝 Post a note: what a note may hold.
// The phone checks a note before posting it, and the big screen checks it again before pinning it up,
// so a hand-made database row can't put anything else on the projector.

export const NOTE_MAX_TEXT = 140;
export const NOTE_MAX_NAME = 30;
export const NOTE_MAX_DRAWING = 300_000; // characters of the data URL, about 220 KB of picture

// Only a plain base64 picture: no links, no SVG, no script.
const DRAWING_URL = /^data:image\/(?:png|webp|jpeg);base64,[A-Za-z0-9+/]+={0,2}$/;

export const isDrawing = value =>
  typeof value === 'string' && value.length <= NOTE_MAX_DRAWING && DRAWING_URL.test(value);

// A clean copy of a note, or null if there's nothing worth pinning up.
export function cleanNote(raw) {
  if (!raw || typeof raw !== 'object') return null;
  const contributor = String(raw.contributor ?? '').trim().slice(0, NOTE_MAX_NAME);
  const submittedAt = Number(raw.submittedAt) || 0;
  if (raw.kind === 'drawing') {
    return isDrawing(raw.drawing) ? { kind: 'drawing', drawing: raw.drawing, contributor, submittedAt } : null;
  }
  const text = String(raw.text ?? '').trim().slice(0, NOTE_MAX_TEXT);
  return text ? { kind: 'text', text, contributor, submittedAt } : null;
}

// Short notes get bigger letters on the board.
export const noteSize = text => (text.length <= 24 ? 'big' : text.length <= 70 ? 'mid' : 'small');
