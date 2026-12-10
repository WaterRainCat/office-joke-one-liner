# Idea: unblocked by a meeting about being blocked

The brief is one sentence (1–199 characters) with one original joke
about office life. The judge compares jokes two at a time and weighs,
in order: (1) it is plainly about office life — meetings, inboxes,
coworkers or managers — and reads as a joke built to land; (2) it
earns a genuine laugh, with a setup that pays off in a surprising turn
rather than a flat or predictable punchline; (3) the premise and
phrasing feel original, not a familiar office cliché or a stock joke
with the nouns swapped; (4) it is clear on one read — setup, turn and
punchline all fit in a single sentence a stranger can follow;
(5) every word pulls toward the laugh, and a shorter, sharper line
beats a padded version of the same idea.

## Candidates

1. **(97 chars, chosen)** "I told my manager I was blocked, so she
   unblocked me by scheduling a meeting about being blocked."
2. **(150 chars)** "Our Monday stand-up is the only meeting where
   fifteen people spend thirty minutes explaining why the work they
   did not do last week still is not done."
3. **(110 chars)** "The office printer only jams when the document is
   urgent, which is how I learned that machines can smell fear."
4. **(112 chars)** "My inbox has 4,000 unread emails, and the only one
   that matters is from IT saying my password expired yesterday."

## Why the first one won

- **(1) On subject, one sentence:** a manager, being blocked, and a
  meeting — three office staples in a single sentence, and the whole
  sentence is the joke. Nothing in it needs a second sentence to land.
- **(2) Genuine laugh, surprising turn:** "blocked" sets up a work
  problem, "unblocked me" promises a solution, and the solution turns
  out to be the most office thing possible — another meeting, about
  the very problem the meeting was supposed to solve. The word does
  a U-turn on itself: the fix is the disease.
- **(3) Fresh:** the blocked/unblocked wordplay is a programmer's
  status-update vocabulary turned back on management, not a recycled
  "meetings are boring" or "my boss is dumb" gag. No "per my last
  email", no pizza-party raise, no printer rage — the worn-out office
  bits are all absent.
- **(4) Clear on one read:** subject, problem, action, punchline —
  a stranger who has sat through one status meeting follows it
  instantly, with no setup left unexplained.
- **(5) Tight:** 97 characters, every clause does work — the first
  half states the problem, the second half delivers the reversal,
  and the repeated word "blocked" is the punchline itself. No
  throat-clearing, no extra adjectives.

## Why the others lost

- Candidate 2 is relatable (everyone has sat through that stand-up),
  but it is a complaint stretched into a sentence, not a joke with a
  turn — the punchline is just "meetings waste time", which the
  reader sees coming from word one. Weaker on 2 and 5, and at 150
  characters it is the padded version of its own idea.
- Candidate 3 has a vivid image (machines smelling fear), but the
  jammed-printer joke is a stock office gag — the premise is the
  cliché itself, with the nouns barely swapped. Weaker on 3, and the
  second half is a different joke stapled onto the first.
- Candidate 4 is relatable (the unread inbox, the expired password),
  but it is an observation, not a joke: there is no turn, only a
  true statement about email. It reads as a sigh, not a punchline —
  weakest on 2.

## Implementation

`main.py` (Python 3.13 standard library only, no network) writes the
chosen line plus a trailing newline to `$MAKEFUN_OUTPUT_DIR/entry.txt`,
defaulting to `/output` and creating the directory if needed. It
validates the line before writing — non-blank, single line, 1–199
characters (the gate), exactly one sentence (one terminal period, no
". " inside, no ! or ?), ASCII English only, and naming something
plainly about office life (manager, meeting, inbox, coworker, boss,
printer, deadline, …) — and exits non-zero if validation fails. The
write is atomic (temp file + rename) and the file is read back and
re-checked against the validated line.
