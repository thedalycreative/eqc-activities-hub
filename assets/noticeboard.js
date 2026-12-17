// The always-on noticeboard on the home page: emoji clues, two-truths cards and notes,
// with a spotlight view and a trainer-only Reveal. Plus the strip of QR codes that feed it.
import { listen, updateAt, removeAt, removeActivity } from '../activity-store.js';
import { esc, requireTrainer, openModal, qrBlock, renderQr, joinUrl, celebrate, toast } from './hub.js';
import { play } from './sound.js';
import { cleanNote, noteSize } from './note-logic.js';

const JOIN = {
  emoji: { path: '/class-games/emoji.html', title: '😀 Emoji Guess', what: 'Make an emoji clue', colour: 't-bulb', copy: 'Clues pop up on the noticeboard' },
  truths: { path: '/class-games/truths.html', title: '🎭 Two Truths & A Lie', what: 'Two truths, the AI adds a lie', colour: 't-pink', copy: 'Entries pop up on the noticeboard' },
  note: { path: '/class-games/note.html', title: '📝 Post a note', what: 'Write or draw anything', colour: 't-lime', copy: 'Notes and drawings pop up on the noticeboard' },
  picker: { path: '/class-games/picker.html', title: '🎰 Name Picker', copy: 'Add your name to the picker' }
};
const KINDS = ['emoji', 'truths', 'note'];

// Three always-on QR codes above the board. Click one to show it full size, with its link.
export function mountJoinStrip(root) {
  root.innerHTML = ['emoji', 'truths', 'note'].map(game => {
    const info = JOIN[game];
    return `
      <button type="button" class="join-card ${info.colour}" data-qr="${game}" aria-label="${esc(info.title)}: show the QR code bigger">
        <span class="qr" aria-hidden="true"></span>
        <span class="join-text">
          <strong>${esc(info.title)}</strong>
          <span class="what">${esc(info.what)}</span>
        </span>
      </button>`;
  }).join('');
  root.querySelectorAll('.join-card').forEach(card => renderQr(card.querySelector('.qr'), joinUrl(JOIN[card.dataset.qr].path), 160));
  root.addEventListener('click', e => {
    const card = e.target.closest('[data-qr]');
    if (card) showJoinQr(card.dataset.qr);
  });
}

export function showJoinQr(game) {
  const info = JOIN[game];
  const box = document.createElement('div');
  box.className = 'center join-modal';
  box.innerHTML = `<h2>${esc(info.title)}</h2><p class="muted">Scan with your phone camera, or type the link.</p>`;
  box.append(qrBlock(info.path));
  const note = document.createElement('p');
  note.className = 'join-note';
  note.textContent = info.copy;
  box.append(note);
  openModal(box);
}

// A small, stable tilt for each card so the board looks pinned up by hand.
const tilt = id => {
  let h = 0;
  for (const c of String(id)) h = (h * 31 + c.charCodeAt(0)) | 0;
  return ((Math.abs(h) % 7) - 3) * 0.6;
};

function emojiBody(item) {
  return `
    <span class="pill nb-cat">${esc(item.category || 'Guess')}</span>
    <div class="nb-clue">${esc(item.clue)}</div>
    <div class="nb-from">from ${esc(item.contributor || 'someone')}</div>
    ${item.revealed ? `<div class="nb-answer">${esc(item.answer)}</div>` : '<div class="nb-hint">Tap to open · guess out loud!</div>'}`;
}

function truthsBody(item) {
  const list = (item.items || []).map((it, i) => `
    <li class="nb-item">
      <span class="num">${i + 1}</span>
      <span class="txt">${esc(it.text)}</span>
      ${item.revealed ? `<span class="stamp ${it.isLie ? 'lie' : 'true'}">${it.isLie ? 'LIE!' : 'TRUE'}</span>` : ''}
    </li>`).join('');
  return `
    <span class="pill nb-cat" style="--c:var(--pink)">🎭 Two truths &amp; a lie</span>
    <h3>${esc(item.name || 'Someone')}'s two truths and a lie</h3>
    <ol class="nb-items">${list}</ol>
    ${item.revealed ? '' : '<div class="nb-hint">Which one is the lie?</div>'}`;
}

function noteBody(item) {
  const from = `<div class="nb-from">from ${esc(item.contributor || 'someone')}</div>`;
  if (item.kind === 'drawing') {
    return `<span class="pill nb-cat" style="--c:var(--lime)">🎨 Drawing</span>
      <img class="nb-drawing" src="${esc(item.drawing)}" alt="Drawing from ${esc(item.contributor || 'someone')}">${from}`;
  }
  return `<span class="pill nb-cat" style="--c:var(--lime)">📝 Note</span>
    <div class="nb-note-text ${noteSize(item.text)}">${esc(item.text)}</div>${from}`;
}

const BODIES = { emoji: emojiBody, truths: truthsBody, note: noteBody };
const bodyFor = (kind, item) => BODIES[kind](item);
const LABELS = { emoji: () => 'Emoji clue', truths: () => 'Two truths and a lie', note: item => (item.kind === 'drawing' ? 'Drawing' : 'Note') };

export function mountNoticeboard(root) {
  const data = { emoji: {}, truths: {}, note: {} };
  let filter = 'all';
  let seen = null;
  let loadedKinds = 0;

  root.innerHTML = `
    <div class="nb-head">
      <div class="row nb-filters" role="group" aria-label="Show">
        <button class="pill nb-filter" data-filter="all" aria-pressed="true">All</button>
        <button class="pill nb-filter" data-filter="emoji" aria-pressed="false">😀 Emoji</button>
        <button class="pill nb-filter" data-filter="truths" aria-pressed="false">🎭 Truths</button>
        <button class="pill nb-filter" data-filter="note" aria-pressed="false">📝 Notes</button>
      </div>
      <button class="btn btn-tomato" id="nb-clear">🧹 Clear board</button>
    </div>
    <div class="nb-board"><div class="nb-grid" aria-live="polite"></div></div>`;
  const grid = root.querySelector('.nb-grid');

  const entries = () => [
    ...Object.entries(data.emoji).map(([id, item]) => ({ kind: 'emoji', id, item })),
    ...Object.entries(data.truths).map(([id, item]) => ({ kind: 'truths', id, item })),
    ...Object.entries(data.note).map(([id, item]) => ({ kind: 'note', id, item: cleanNote(item) }))
  ].filter(e => e.item && typeof e.item === 'object')
    .sort((a, b) => (b.item.submittedAt || 0) - (a.item.submittedAt || 0));

  function render() {
    const list = entries();
    if (!list.length) {
      grid.innerHTML = `
        <div class="nb-empty">
          <p>📌 The noticeboard is empty.</p>
          <p class="muted">Scan a QR code to post the first card!</p>
        </div>`;
      seen = new Set();
      return;
    }
    const fresh = seen ? list.filter(e => !seen.has(e.kind + e.id)) : [];
    grid.innerHTML = list.map(({ kind, id, item }) => `
      <article class="nb-card nb-${kind}${item.revealed ? ' revealed' : ''}" data-kind="${kind}" data-id="${esc(id)}"
        tabindex="0" role="button" style="--tilt:${tilt(id)}deg"
        ${filter !== 'all' && filter !== kind ? 'hidden' : ''}
        aria-label="${LABELS[kind](item)} from ${esc(item.contributor || item.name || 'someone')}">
        <button class="nb-delete" aria-label="Delete this card" title="Delete">✕</button>
        ${bodyFor(kind, item)}
      </article>`).join('');
    fresh.forEach(e => grid.querySelector(`.nb-card[data-kind="${e.kind}"][data-id="${CSS.escape(e.id)}"]`)?.classList.add('pop-in', 'wiggle'));
    if (fresh.length) play('pop');
    seen = new Set(list.map(e => e.kind + e.id));
  }

  function spotlight(kind, id) {
    const item = kind === 'note' ? cleanNote(data.note[id]) : data[kind][id];
    if (!item) return;
    const box = document.createElement('div');
    box.className = `spotlight nb-${kind}`;
    const paint = current => {
      box.innerHTML = `
        <div class="spot-body">${bodyFor(kind, current)}</div>
        <div class="row" style="justify-content:center;margin-top:24px">
          ${kind === 'note' ? '' : current.revealed ? '<span class="pill" style="--c:var(--lime)">✅ Revealed</span>' : '<button class="btn btn-big btn-bulb reveal-btn">✨ Reveal</button>'}
        </div>`;
    };
    paint(item);
    openModal(box, { wide: true });
    box.addEventListener('click', async e => {
      if (!e.target.closest('.reveal-btn')) return;
      if (!(await requireTrainer())) return;
      const latest = { ...data[kind][id], revealed: true };
      try {
        await updateAt(`${kind}/${id}`, { revealed: true });
      } catch (err) {
        toast('Could not save the reveal. Check the connection.', { tone: 'bad' });
        return;
      }
      box.classList.add('flipping');
      const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
      setTimeout(() => {
        paint(latest);
        play('ding');
        celebrate();
      }, reduce ? 0 : 300);
      setTimeout(() => box.classList.remove('flipping'), reduce ? 0 : 650);
    });
  }

  async function clearBoard() {
    if (!(await requireTrainer())) return;
    const box = document.createElement('div');
    box.className = 'center';
    box.innerHTML = `
      <h2>🧹 Clear the noticeboard?</h2>
      <p class="muted">This removes every emoji, truths and note card, for everyone.</p>
      <div class="row" style="justify-content:center">
        <button class="btn btn-tomato confirm-yes">Yes, clear it</button>
        <button class="btn confirm-no">Keep them</button>
      </div>`;
    const modal = openModal(box);
    box.querySelector('.confirm-no').onclick = modal.close;
    box.querySelector('.confirm-yes').onclick = async () => {
      modal.close();
      try {
        await Promise.all(KINDS.map(kind => removeActivity(kind)));
        toast('Board cleared. Fresh start!', { tone: 'good' });
      } catch {
        toast('Could not clear the board. Check the connection.', { tone: 'bad' });
      }
    };
  }

  root.addEventListener('click', async e => {
    const qr = e.target.closest('[data-qr]');
    if (qr) return showJoinQr(qr.dataset.qr);
    const chip = e.target.closest('.nb-filter');
    if (chip) {
      filter = chip.dataset.filter;
      root.querySelectorAll('.nb-filter').forEach(c => c.setAttribute('aria-pressed', String(c === chip)));
      grid.querySelectorAll('.nb-card').forEach(c => { c.hidden = filter !== 'all' && c.dataset.kind !== filter; });
      return;
    }
    if (e.target.closest('#nb-clear')) return clearBoard();
    const del = e.target.closest('.nb-delete');
    const card = e.target.closest('.nb-card');
    if (del && card) {
      e.stopPropagation();
      if (!(await requireTrainer())) return;
      try { await removeAt(`${card.dataset.kind}/${card.dataset.id}`); } catch { toast('Could not delete that card.', { tone: 'bad' }); }
      return;
    }
    if (card) spotlight(card.dataset.kind, card.dataset.id);
  });
  root.addEventListener('keydown', e => {
    const card = e.target.closest?.('.nb-card');
    if (card && (e.key === 'Enter' || e.key === ' ') && e.target === card) {
      e.preventDefault();
      spotlight(card.dataset.kind, card.dataset.id);
    }
  });

  const onRows = kind => rows => {
    data[kind] = rows || {};
    loadedKinds++;
    if (loadedKinds >= KINDS.length || seen) render();
  };
  Promise.all(KINDS.map(kind => listen(kind, onRows(kind)))).catch(() => {
    grid.innerHTML = '<div class="error-box">Could not reach the noticeboard database. Check the internet connection and refresh.</div>';
  });
}
