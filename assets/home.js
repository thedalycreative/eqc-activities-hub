// Home page wiring: tabs, light/dark switch, trainer buttons, QR strip, noticeboard, picker, game tiles and battle stage.
import { isTrainer, lockTrainer, requireTrainer, toast } from './hub.js';
import { muteButton } from './sound.js';
import { mountNoticeboard, mountJoinStrip } from './noticeboard.js';
import { mountPicker } from './picker.js';
import { openBattle, hasSavedBattle } from './battle-stage.js';

// ── Tabs ──────────────────────────────────────────────────────
// Bootstrap's tab plugin does the switching. The address bar keeps the open tab (/#games),
// so a refresh lands on the same tab. Old /#picker and /#noticeboard links open Home.
const TABS = ['home', 'games', 'activities', 'clones'];
const OLD_LINKS = { picker: 'home', noticeboard: 'home' };
const tabButton = name => document.getElementById(`tab-${name}`);

function showTab(name) {
  const button = tabButton(name);
  if (button && window.bootstrap) window.bootstrap.Tab.getOrCreateInstance(button).show();
}

TABS.forEach(name => tabButton(name).addEventListener('shown.bs.tab', () => {
  const url = name === 'home' ? location.pathname + location.search : `#${name}`;
  history.replaceState(null, '', url);
  // The claw machine measures its glass to lay out the capsules, and it can't measure a hidden tab.
  if (name === 'home') window.dispatchEvent(new Event('resize'));
}));

const openTabFromAddress = () => {
  const hash = location.hash.slice(1);
  const name = OLD_LINKS[hash] || hash;
  if (TABS.includes(name)) showTab(name);
};
window.addEventListener('hashchange', openTabFromAddress);

// Number keys 1 to 4 jump between tabs, unless someone is typing or a pop-up is open.
document.addEventListener('keydown', e => {
  if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || e.repeat) return;
  const index = ['1', '2', '3', '4'].indexOf(e.key);
  if (index < 0) return;
  if (e.target instanceof Element && e.target.closest('input, textarea, select, [contenteditable]')) return;
  if (document.querySelector('.modal-backdrop') || document.body.matches('.stage-open, .picker-theatre')) return;
  showTab(TABS[index]);
});

// ── Light and dark ────────────────────────────────────────────
// No saved choice: copy the computer's setting, and keep following it.
// Pick the opposite of the computer's setting: remember it. Pick the same again: forget it.
const THEME_KEY = 'eqc-theme';
const lightQuery = matchMedia('(prefers-color-scheme: light)');
const systemTheme = () => (lightQuery.matches ? 'light' : 'dark');
const savedTheme = () => {
  try { return localStorage.getItem(THEME_KEY); } catch { return null; }
};
const currentTheme = () => document.documentElement.dataset.bsTheme === 'light' ? 'light' : 'dark';

const themeBtn = document.createElement('button');
themeBtn.type = 'button';
themeBtn.className = 'btn btn-round theme-btn';

function applyTheme(theme) {
  document.documentElement.dataset.bsTheme = theme;
  const next = theme === 'dark' ? 'light' : 'dark';
  themeBtn.textContent = theme === 'dark' ? '☀️' : '🌙';
  themeBtn.setAttribute('aria-label', `Switch to ${next} mode`);
  themeBtn.title = `Switch to ${next} mode`;
}

function chooseTheme(theme) {
  try {
    if (theme === systemTheme()) localStorage.removeItem(THEME_KEY);
    else localStorage.setItem(THEME_KEY, theme);
  } catch { /* private browsing: the switch still works for this visit */ }
  applyTheme(theme);
}

themeBtn.addEventListener('click', () => chooseTheme(currentTheme() === 'dark' ? 'light' : 'dark'));
lightQuery.addEventListener('change', () => {
  const saved = savedTheme();
  if (saved !== 'light' && saved !== 'dark') applyTheme(systemTheme());
});
applyTheme(currentTheme());

// ── Trainer lock and mute ─────────────────────────────────────
const chip = document.createElement('button');
chip.type = 'button';
chip.className = 'pill trainer-chip';
const paintChip = () => {
  const on = isTrainer();
  chip.innerHTML = `<span aria-hidden="true">${on ? '🔓' : '🔒'}</span><span class="chip-label">${on ? 'Trainer mode' : 'Trainer locked'}</span>`;
  chip.setAttribute('aria-label', on ? 'Trainer mode: click to lock' : 'Trainer locked: click to enter the PIN');
  chip.title = on ? 'Click to lock the trainer buttons on this computer' : 'Click to enter the trainer PIN';
  chip.style.setProperty('--c', on ? 'var(--lime)' : 'var(--paper)');
};
chip.onclick = async () => {
  if (isTrainer()) { lockTrainer(); toast('Trainer buttons locked on this computer.'); }
  else await requireTrainer();
};
document.addEventListener('trainer-change', paintChip);
paintChip();
document.getElementById('toolbar').append(chip, muteButton(), themeBtn);

// ── Home: QR codes, noticeboard and Name Picker ───────────────
mountJoinStrip(document.getElementById('join-strip'));
mountNoticeboard(document.getElementById('noticeboard-root'));
mountPicker(document.getElementById('picker-root'), { compact: true });

// ── Game tiles ────────────────────────────────────────────────
document.getElementById('games').addEventListener('click', e => {
  if (e.target.closest('[data-game="battle"]')) openBattle();
});

// Open the tab named in the address (/#games), now that everything is mounted.
openTabFromAddress();

// If a Prompt Battle was running when this page was closed or refreshed, bring it back.
if (hasSavedBattle()) openBattle({ resumeOnly: true });
