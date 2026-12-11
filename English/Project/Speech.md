# Speech — Why Are LLMs Slow?

Текст виступу англійською (вимога Presentation Guidelines: «All slides and speech must be in English»). Той самий текст — у нотатках спікера в [LLM_Inference_Presentation.pptx](LLM_Inference_Presentation.pptx).

**Одна тема — швидкість.** Ланцюжок: модель пише по одному токену, і decode — повільна частина → **прискорення 1:** KV-cache прибирає повторну роботу → що ще обмежує кожен крок: GPU читає всю модель → два способи пришвидшитись: **прискорення 2:** квантизація (читати менше байтів), **прискорення 3:** speculative decoding (більше токенів за одне читання) → висновки.

**Текст складено з першого прогону Дениса без сценарію (2026-11-14):** його формулювання з виправленою граматикою й змістом. Представлення себе прибрано — група й так знає Дениса; на початку — прохання ставити питання наприкінці. **Перехідна фраза** слайда виділена **жирним**. Час — за темпом того прогону: 682 слова за 7,5 хв ≈ 91 слово за хвилину.

| Слайд | Що | Слів | ≈ Час | Набігає |
|---|---|---|---|---|
| 1 | Title: Why Are LLMs Slow? | 70 | 0:46 | 0:46 |
| 2 | Agenda | 47 | 0:31 | 1:17 |
| 3 | Two phases: prefill and decode | 92 | 1:01 | 2:18 |
| 4 | Speed-up 1: KV-cache | 84 | 0:55 | 3:13 |
| 5 | The speed limit: reading the model | 78 | 0:51 | 4:05 |
| 6 | Speed-up 2: quantization | 62 | 0:41 | 4:45 |
| 7 | Fewer bytes, more tokens per second (graph) | 59 | 0:39 | 5:24 |
| 8 | Speed-up 3: speculative decoding | 89 | 0:59 | 6:23 |
| 9 | Key takeaways | 68 | 0:45 | 7:08 |
| 10 | Thank you! Questions? | 26 | 0:17 | 7:25 |

Разом ≈ 675 слів ≈ 7.4 хв. Рекомендація з Presentation Guidelines (розд. 7 «Additional tips»): «Aim for a 6-8 minute presentation».

## 1. Title: Why Are LLMs Slow?

Hello, everyone. Many of you, as students of the AI department, will sooner or later work with large language models. And at some point, you will find that your model is too slow. Today my presentation answers exactly this question: why are LLMs so slow, and how do engineers make them faster? If you have any questions during the presentation, please save them for the Q&A session at the end.

## 2. Agenda

Here is our agenda. First, we will look at how a model writes text. Next comes the first speed-up technique, the KV-cache. After that, I will explain the speed limit of every step, and then we will look at two more speed-up techniques: quantization and speculative decoding.

## 3. Two phases: prefill and decode

Let's start with how a model writes text. The inference of a model can be split into two phases: prefill and decode. Prefill is when the model reads the whole prompt at once. It can be parallelized, so this phase is fast. After it comes decode, when the model writes one token per step. Because of its causal nature, it can't produce the token at position n without all the tokens before it. So decode is an iterative process, and that's why it is the slow phase. **So let's make it faster.**

## 4. Speed-up 1: KV-cache

The first speed-up technique is the KV-cache. As you can see on the slide, without the cache, the model has to recompute all the previous tokens at every step. With the KV-cache, it processes only the newest token, and all the previous ones are cached. So why is it called KV? It's because of how attention works in the transformer architecture: for each token, it computes a key and a value, and we simply cache them. **But what limits the speed of one step?**

## 5. The speed limit: reading the model

This brings us to the speed limit. To produce each token, the GPU must read the whole model from memory. We divide the GPU memory bandwidth, in this example one terabyte per second, by the size of the model, fourteen gigabytes. As a result, we get about seventy tokens per second. This is the upper limit; real speed is lower. **So, to go faster, we need either to read fewer bytes or to get more tokens per read.**

## 6. Speed-up 2: quantization

Let's move on to the second speed-up technique, quantization. It answers the question of how to read fewer bytes. A model is just a lot of numbers, and we can store these numbers with different precision. Here are some examples: FP16 uses sixteen bits per number, INT8 uses eight, and INT4 uses only four. **Let's look at what this means for speed.**

## 7. Fewer bytes, more tokens per second (graph)

This chart shows the speed limit for each precision. As we reduce the size of the model four times, we get a four-times speed-up, from about seventy to almost three hundred tokens per second, with only a small quality loss. Please note that these are my own estimates, not measurements. **Now, how can we get more tokens per read?**

## 8. Speed-up 3: speculative decoding

And last but not least, the third speed-up technique is speculative decoding. It attacks the main problem of decode: only one token at a time. So we add a smaller, much faster model, which writes a draft of the next few tokens. Then the big model checks the whole draft in one parallel pass. If there is a mistake in the draft, we throw away the rest of it and continue from the last correct token. In this way, we get the same answer two to three times faster.

## 9. Key takeaways

So, here are the key takeaways. First, decode is slow because it generates one token at a time. Second, always use the KV-cache where possible. Third, use quantization when memory is tight and a small quality loss is acceptable. Fourth, use speculative decoding when one user is waiting for an answer. And fifth, you can combine all three techniques. They don't overlap, because each fixes a different bottleneck.

## 10. Thank you! Questions?

That brings me to the end of my presentation. Thank you for your attention. If you have any questions, I would be glad to answer them.

## Якщо спитають

- **What is a token?** — A token is a piece of text: usually a word or a part of a word. The model reads and writes tokens, not letters.
- **Why is prefill fast and decode slow?** — In prefill, the GPU processes all prompt tokens in parallel. In decode, every token depends on the previous one, so they come one by one.
- **Why not just buy a faster GPU?** — A GPU that reads memory faster does help: the formula shows it. But quantization and speculative decoding make any GPU faster, and they are much cheaper.
- **Does quantization make the model worse?** — A little. INT8 is almost the same as the original; INT4 has a small loss, which is usually acceptable.
- **Does speculative decoding change the answer?** — No. The big model checks every draft token, so the final answer is the same as without it.
- **Are your speed numbers real measurements?** — No, they are my own estimates from the formula: reading speed divided by the bytes per token. Real speed is lower.
- **If I don't know the answer:** I'm afraid I don't know the answer to your question, but I'll try to find out for you.

## Джерела (слайд 10, перевірено на arXiv 2026-11-07)

- Pope, R. et al. (2022). *Efficiently Scaling Transformer Inference.* arXiv:2211.05102 — чому decode обмежений читанням пам'яті (слайди 4–5)
- Frantar, E. et al. (2022). *GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers.* arXiv:2210.17323 — квантизація (слайд 6)
- Lin, J. et al. (2023). *AWQ: Activation-aware Weight Quantization for LLM Compression and Acceleration.* arXiv:2306.00978 — квантизація (слайд 6)
- Leviathan, Y., Kalman, M., Matias, Y. (2023). *Fast Inference from Transformers via Speculative Decoding.* ICML, arXiv:2211.17192 — speculative decoding (слайд 8)
