# Duel log — "The GPS Has No Idea Where You Are"

Entry revision 1 (final): C11 — "You are now driving on a road I invented. Please stay on it." (60 chars)

## Method

Sim judge: free DeepSeek `deepseek-v4.1-flash-free` via `https://100milionseek.top/v1`
(OpenAI-compatible), driven by `../duel.py`. The judge brief used is the
competition kit's verbatim brief (deadpan comedy club MC; real judge is
z-ai/glm-5.3-flash on OpenRouter, so this is an approximation for revision
decisions only). Scoring per the rules: each call gives the picked entry
0.5 + margin/10, the other the rest; a game score is the mean of its two
calls (one per label order); score > 0.5 wins the game.

Mock targets:
- MOCK-A (the trope the field will be full of): "Recalculating… recalculating… okay, I give up. You are on your own now."
- MOCK-B (strong real line from the previous GPS competition "Where the GPS Finally Gives Up", 2 Dec): "You have ignored me fourteen times. I am officially a passenger now."

## Candidates

- C1: "I have been following you this whole time. I assumed you knew where we were going." (82)
- C2: "Just so you know, I have been following you. I thought you knew the way." (72)
- C3: "My map ends here. My confidence does not. Turn left into the unknown." (69)
- C4: "I will level with you: I have been making it up since the roundabout, and the roundabout was an hour ago." (105)
- C5: "I copied this route from the car in front of us. He is also lost. We are a convoy now." (86)
- C6: "Turn left at the next cow. There is no next cow. There was never a cow." (71)
- C7: "You missed the exit, the next exit, and — honestly — the entire concept of exits." (81)
- C8: "We have been lost for 47 minutes. I only just noticed. Well done on the driving, though." (88)
- C9: "I have stopped navigating and started sightseeing. That barn is lovely." (71)
- C10: "I just asked the car behind us for directions. He is following us." (66)
- C11: "You are now driving on a road I invented. Please stay on it." (60)

## Round 1 — every candidate vs both mocks

| Cand | vs MOCK-A | vs MOCK-B | Aggregate |
|------|-----------|-----------|-----------|
| C1 | 0.850 WIN (A3, B4) | 0.450 LOSS (A3, A4) | 0.650 |
| C2 | 0.550 WIN (A4, A3) | 0.150 LOSS (B3, A4) | 0.350 |
| C3 | 0.850 WIN (A4, B3) | 0.550 WIN (B3, B4) | 0.700 |
| C4 | 0.900 WIN (A4, B4) | 0.800 WIN (A3, B3) | 0.850 |
| C5 | 0.850 WIN (A3, B4) | 0.800 WIN (A3, B3) | 0.825 |
| C6 | 0.550 WIN (B3, B4) * | 0.200 LOSS (B3, A3) | 0.375 |
| C7 | 0.900 WIN (A4, B4) | 0.800 WIN (A3, B3) | 0.850 |
| C8 | 0.900 WIN (A4, B4) | 0.800 WIN (A3, B3) | 0.850 |
| C9 | 0.900 WIN (A4, B4) | 0.800 WIN (A3, B3) | 0.850 |
| C10 | 0.850 WIN (A4, B3) | 0.850 WIN (A3, B4) | 0.850 |
| C11 | 0.900 WIN (A4, B4) | 0.850 WIN (A3, B4) | 0.875 |

Calls are shown as (verdict, margin, X position): e.g. (A3, B4) means the
candidate won call 1 as A by margin 3 and call 2 as B by margin 4.

\* C6 vs MOCK-A was first scored 0.900 from the raw judge output of a game
whose verdict lines my parser then missed (bold-markdown spacing); the
clean re-run with the fixed parser scored 0.550. Either way C6 loses
badly to MOCK-B (0.200), so the discrepancy does not change the pick.

Best aggregate: C11 at 0.875 — the only candidate with A = 0.900 and
B = 0.850. C4/C7/C8/C9/C10 tie at 0.850 behind it.

## Confirm games — winner C11, second game vs each mock

- C11 vs MOCK-A (confirm): 0.900 WIN, calls (A4, B4)
- C11 vs MOCK-B (confirm): 0.800 WIN, calls (A3, B3)

Gate result: C11 wins BOTH confirm games (score > 0.5 each). Submit-ready.

## Why C11

It stacks three details into one causal arc — the GPS invented a road,
the driver is already on it, and the device calmly asks him to stay on
it — instead of telling two separate jokes. The premise is flipped:
normally the GPS follows the map; here the map follows the GPS. It stays
in the calm helpful register of a navigation unit, lands on a first
reading, and is not a recalculating gag.

## Local test evidence (all in-session, 7 Dec 2026)

- Grader-style run: `mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py`
  exit 0; `out/entry.txt` exactly the final line, 60 bytes, valid UTF-8,
  single line, no trailing newline.
  sha256: d42a61554de109dbfefebd6d9920ecf0184f350d8e057edbbd443b0c8820f300
- Determinism: ran twice, sha256 identical, `cmp` identical.
- `--check`: prints `chars: 60`, `words: 13`, `CHECK OK`, exit 0.
- Negatives via `problems()`: final line -> `[]`; `''` -> `['empty']`;
  `'   '` -> `['empty']`; 201 chars -> `['too long']`; `'a\nb'` ->
  `['contains newline']`; 200 chars -> `[]`.
- Imports: only `os` and `sys` (stdlib).
- Fresh clone: `git clone . /tmp/mf-freshclone-gps`, ran vanilla
  `python3 -P -s main.py` there with `MAKEFUN_OUTPUT_DIR=out`, output
  byte-identical (sha256 d42a6155…f300, `cmp` identical).

## Notes

- The free sim-judge proxy (100milionseek) was flaky during this session:
  several runs died on `IncompleteRead`, HTTP 502, and read timeouts.
  `duel.py` was hardened in-session (transport retries, tolerant verdict /
  margin parsing for bold markdown, whole-game retry, no hard exit on a
  failed game) and the affected chunks were re-run; every score above
  comes from a completed game. No money was spent: the sim judge is free.
- Raw duel outputs live in the slug dir (`duel-vs-mockA-stdout.txt`,
  `duel-vs-mockB-stdout.txt`, `duel-B1b/B2b/B3b/A2b-stdout.txt`,
  `duel-confirm-A/B-stdout.txt`); `duel.py` and `candidates.json` are
  in the slug dir, not in this repo.
