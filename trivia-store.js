// Trivia Live's live data, in the Supabase project "trivia".
// Same functions as activity-store.js, pointed at a different project.
// That project only takes game type "quiz", activities named quiz-CODE and names up to 24 characters.
import { createStore, PROJECTS } from "./store-core.js";

export { ensureConnection, id, makeCode } from "./store-core.js";

export const {
  supabase, listen, write, removeAt, updateAt, removeActivity, writeMany,
  createSession, listenSession, setSessionStatus, joinSession
} = createStore(PROJECTS.trivia);
