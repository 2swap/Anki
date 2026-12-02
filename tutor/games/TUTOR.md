# Minigames

A minigame is a question of its own: a small interactive exercise with a goal, posted as the thread's next question in place of a typed one. It runs in the page, under a one-line prompt, in a sandboxed frame. It lets the student try an idea with their own hands: satisfy a rule, vary a parameter, step through a process. There is no answer box: **the question is answered when the student reaches the goal**, which your code reports with `Game.solved(...)`. The page also offers a "Skip" button.

## When

- Mainly to **introduce** an idea that's best learned by trying it, such as a puzzle whose rule is the definition: tricolor a knot, color a graph, find a permutation that solves a puzzle, sort with only swaps, wire gates to make XOR, drag a slider to see Hardy–Weinberg frequencies drift. Also after a miss, when hands-on practice would fix it better than a picture.
- Not for anything a sentence of feedback covers just as well, and not for vocabulary or facts.
- Use one when a thread has found a real gap or is introducing a new idea, at most about one per thread every 4 questions. Writing one takes you a while, and the other threads wait meanwhile, so write it after everything else (see "How").
- Don't post one when the submission carries `next_kind`: the next question must be that kind. Games count as neither kind.
- Build the game around one idea with one clear goal; don't bolt a game onto a typed question. The questions after it can then ask about what the game showed.

## How

1. Grade, reply, and add the other threads' next questions first, as always.
2. Add the game question: `"kind": "game"`, with `id`, `thread`, `topic`, and a `prompt` of one short sentence stating the goal ("Find a tricoloring of this knot.", "Wire the gates so the output is XOR."). No `items` and no answer box. The page shows "Building a minigame…" under it until the game arrives.
3. Write `live/games/<question id>.html`. Nothing else is needed; the page finds it by id. Rewriting the file reloads the game.
4. The completion criterion is in your code: call `Game.solved(detail)` exactly when the goal in the prompt is reached, and not before. The goal must be reachable, and the student must be able to tell from the board when they've gone wrong and try again (a Reset button helps).

**Read `games/examples/tricoloring.html` before writing your first game in a session.** It's a complete working example: copy its structure. Its knot engine builds a diagram (crossings, arcs, over/under) from any closed parametric space curve, so reuse it for any knot-diagram game.

## The file

The file is an HTML **fragment**: a `<style>`, the markup, and a `<script>`. No `<html>`, `<head>` or `<body>`; the server wraps it in a page that provides:

- **CSS variables** that follow light/dark mode: `--ink`, `--muted`, `--line`, `--accent`, `--good`, `--bad`, `--surface`. Use them (or `Game.colors`) for every color, never fixed black or white. The background is transparent.
- **Base styles** for `button` (`.active` for a selected one), `svg`, `.row` (a flex row) and `.status` (with `.good` / `.bad`).
- **`Game`**, a small helper object:
  - `Game.solved(detail)`: call when the student reaches the goal. `detail` is a short phrase saying what they did ("found a tricoloring of the trefoil"). Only the first call counts: it ends the question, which reaches you as the submission `[solved] <detail>`.
  - `Game.colors`: six distinct colors that read well in both modes.
  - `Game.svg(tag, attrs, parent)` and `Game.el(tag, attrs, text, parent)` create SVG and HTML elements.

Rules:

- Plain JavaScript, inline. No libraries, imports, fonts, images or requests: the frame's Content-Security-Policy blocks them all.
- The frame is sandboxed: no `alert`/`confirm`/`prompt`, no `localStorage` or cookies (they throw), no popups. Show messages in the page itself.
- The column is about 360–460 px wide. Draw in SVG with a fixed `viewBox` and `width: 100%`, so it scales. Keep the game under about 500 px tall; the frame resizes to fit its content.
- Under about 250 lines. One idea, one goal, with clear win and fail states shown in a status line. A one-line instruction above the board is fine. Don't explain the theory behind the game; that's for feedback.
- Clicking is the main input. Make click targets generous (e.g. a wide invisible stroke over thin lines).
- No randomness unless the game needs it, and then make every round solvable.

## Messages

A game question ends with an ordinary `{"submission": {"id", "answer"}}` message (with `next_kind` or `switch_subject` as for any submission). Grade it and post the thread's next question as usual. `answer` is one of:

- `[solved] <detail>`: the student reached the goal (`detail` is what your code passed to `Game.solved`). Grade `"full"`, set `correct` to a few words naming what they found, and use `feedback` for the idea the game showed. The next question can now test that idea without the game, cold: a game success is scaffolded evidence (see "Scaffolded success is weak evidence" in `CLAUDE.md`).
- `[skipped]`: the student gave up. Grade `"none"`, put the solution in `correct`, and teach the idea in `feedback`; then go one step down, as for any miss.
- `[game failed to load]`: the game failed twice and was dropped. Grade `"skipped"`, teach the idea briefly in `feedback`, and move on with a typed question.

`{"game_error": {"id", "error"}}`: the game threw an error in the student's browser (with a line number in your file when there is one). Fix the same file once. If the fixed version fails too, it's dropped and the question ends as `[game failed to load]`.
