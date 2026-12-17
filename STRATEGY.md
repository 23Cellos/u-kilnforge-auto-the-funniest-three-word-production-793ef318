# Strategy

## Brief, exactly as gated

- One line, at most 140 characters, UTF-8, not only whitespace.
- Exactly three words before the parenthesis: a production outage alert, then a brief parenthetical reason.
- The judge checks form first, then the sharpness of the laugh, then whether the parenthetical is brief, specific to real production trouble (deploys, pagers, latency, rollbacks, on-call), and funnier than an explanation would be. After that: a fresh angle over a recycled meme, and memorability in a team chat.

## Method

I generated more than 30 candidates across distinct clusters (pager/on-call, deploy and rollback, monitoring blind spots, infrastructure symptoms, incident-response behaviour, and business impact), then scored the shortlist privately on originality, specificity, concrete lived detail, surprise, rhythm, and judge appeal. Candidates that failed the form gate in spirit were cut first, however funny they were: a clever observation that does not read as an outage alert loses to any genuine three-word alert.

Shortlist, including the reason each runner-up was cut:

| Candidate | Why it lost |
| --- | --- |
| Graphs Still Green (users screaming otherwise) | Sharpest irony, but the alert itself reads as a status report; the outage only arrives in the parenthesis. Form risk. |
| Incident Bridge Saturated (twelve people saying hello) | Very lived and visual, but a saturated bridge is response load, not the production trouble itself. |
| Database Dropping Connections (pool sized for optimism) | Specific and clever, but the laugh is milder and narrower: it needs the connection-pool detail to land. |
| Pager Buzzing Violently (in my pocket, at dinner) | Broadly relatable, but the pager-at-dinner cluster is crowded and sits close to the brief's own exemplars. |
| Certificate Expired Quietly (renewal email unread) | Concrete and true, but a well-worn incident trope told in an expected way. |
| Deploy Triggered Rollback (success, technically) | Clean form, but "success, technically" explains the irony instead of adding a new beat. |

## Chosen line

> Rollback Button Decorative (pressed it three times)

- **Form:** `Rollback`, `Button`, `Decorative` — exactly three plain words before the parenthesis, no punctuation to misparse, title case for the alert and lower case for the reason, matching the brief's examples. Rollback is named in the judge's own list of specific production trouble.
- **Surprise:** "Decorative" is the wrong adjective on purpose. A rollback button is supposed to be the calm, rehearsed escape hatch; calling it decorative says, without explaining, that pressing it does nothing.
- **Concrete lived detail:** "pressed it three times" is an action every incident responder recognises — the first press is procedure, the second is hope, the third is denial. It adds a second, escalating beat instead of an explanation.
- **Rhythm:** two short beats land the subject, one long deflating word ("Decorative") lands the joke, then the flat counted phrase at the end tapers off like someone giving up.
- **Length:** 51 characters including the parenthesis, one line, safely under the 140-character gate with no trailing explanation to dilute the punchline.

## Verification

`python3 main.py` asserts the length and the three-word form, prints the line, and writes it to `/output/entry.txt` when writable, otherwise to `./entry.txt`.
