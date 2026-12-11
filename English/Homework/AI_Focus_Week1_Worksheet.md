# AI in Focus — Week 1 Worksheet — сирий текст

Автоматично витягнуто з `AI_Focus_Week1_Worksheet.pdf` · 2026-10-02

> Це **дослівний текст** для швидкого пошуку — не конспект. Формули можуть бути спотворені,
> за точним записом — у сам PDF.

---

## Сторінка 1

AI in Focus — Weekly Task
Week 1: "Why Do Language Models Hallucinate?" | Level: C1
Name: _______________________ Date: _______________ Time: 30–40 min
Step 1 — Read (6 min)
Read the text once at normal pace. Don't stop for unknown words — you'll need the whole picture for Steps 2 and 3.
Large language models occasionally produce statements that sound confident but are factually wrong — a
phenomenon researchers call "hallucination." The term is borrowed from psychology, though many linguists argue
the analogy is misleading, since the model is not perceiving anything; it is simply predicting the most statistically
likely next word.
Several mechanisms appear to contribute to this behaviour. First, a model is trained to complete text, not to verify
facts, so when it lacks reliable information on a topic, it may generate a plausible-sounding answer rather than
admit uncertainty. Second, if the training data itself contains errors, outdated claims, or contradictory sources, the
model has no built-in way to weigh their reliability. Third, techniques such as reinforcement learning from human
feedback (RLHF) can inadvertently reward answers that sound fluent and confident over answers that are cautious
but correct, since human raters tend to prefer decisive responses.
Some researchers believe hallucination can never be fully eliminated in current architectures, since it may be an
unavoidable by-product of how these systems generate language one token at a time. Others are more optimistic,
pointing to techniques such as retrieval-augmented generation, which allows a model to consult external documents
before answering, and self-consistency checks, where a model compares several of its own answers before
committing to one.
For now, most experts agree on one point: users should treat model outputs as a first draft rather than a verified
answer, particularly in domains such as law, medicine, or finance, where a confidently wrong statement can cause
real harm.

## Сторінка 2

Step 2 — Claim-Strength Sort (10 min)
Each statement below is adapted from the text. Decide how strongly it is presented: STRONG (stated as established
fact), HEDGED (qualified — "may," "tend to," "argue"), or SPECULATION/OPINION (a belief, prediction, or
recommendation). Write S / H / O next to each.
1. Large language models occasionally produce statements that sound confident but are factually wrong. [ ___
]
2. A model is trained to complete text, not to verify facts. [ ___ ]
3. Retrieval-augmented generation allows a model to consult external documents before answering. [ ___ ]
4. Many linguists argue the hallucination analogy is misleading. [ ___ ]
5. It may generate a plausible-sounding answer rather than admit uncertainty. [ ___ ]
6. Human raters tend to prefer decisive responses over cautious ones. [ ___ ]
7. Some researchers believe hallucination can never be fully eliminated in current architectures. [ ___ ]
8. Others are more optimistic about techniques like self-consistency checks solving the problem. [ ___ ]
9. Users should treat model outputs as a first draft rather than a verified answer. [ ___ ]
Step 3 — Cause / Solution / Not Mentioned (12 min)
Sort the items below into the correct column, based only on what the text says — not on what you already know about
AI. Some items are deliberate traps: real AI concepts that this particular text never mentions.
1. Next-token prediction (the model predicts the most likely next word)
2. Unreliable or contradictory training data
3. RLHF rewarding fluent, confident-sounding answers
4. Lack of a built-in way to weigh source reliability
5. Retrieval-augmented generation (RAG)
6. Self-consistency checks
7. Treating model outputs as a first draft, not a verified answer
8. Chain-of-thought prompting
9. Model quantization
10. Temperature scaling
11. Watermarking AI-generated text
Sorting grid:
CAUSE OF HALLUCINATION PROPOSED SOLUTION NOT MENTIONED IN THIS TEXT

## Сторінка 3

Step 4 — Written Response (7 min)
In 3–4 sentences, take a position: do AI companies bear the main responsibility for preventing hallucination, or does
the responsibility lie with the user? Try to use at least one hedging expression from the text (e.g. "it appears that,"
"some would argue," "tend to").
