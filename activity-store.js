// The hub's live data, in the Supabase project "master-general".
// Every page uses this file, except Trivia Live, which uses trivia-store.js (project "trivia").
import { createStore, PROJECTS } from "./store-core.js";

export { ensureConnection, id, makeCode } from "./store-core.js";

export const paths = {
  yearbook: "yearbook",
  truths: "truths",
  slot: "slot",
  emoji: "emoji"
};

export const {
  supabase, listen, write, removeAt, updateAt, removeActivity, writeMany,
  createSession, listenSession, setSessionStatus, joinSession
} = createStore(PROJECTS.master);
