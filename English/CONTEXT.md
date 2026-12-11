# Англійська мова

Оновлено: 2026-09-24 · джерело: матеріали викладача (завантажені 2026-09-18, розкладені 2026-09-23)
· що зробити — [TODO.md](TODO.md)

## Загальне

- Викладач, форма контролю, повна розкладка балів — _не відомі_.
- **Презентація на семестр — до 15 балів до екзаменаційної оцінки.** Вимоги —
  [Project/Presentation_Guidelines.md](Project/Presentation_Guidelines.md), тему кожен обирає сам (сказав Денис 2026-09-21, підтвердив 2026-09-24).
- Дедлайн презентації за вимогами — **остання пара семестру**; Денис назвав внутрішній дедлайн на тему — 2026-09-25.

## Програма курсу

Офіційної програми нема. Є перелік тем семестру, з якого обирають тему презентації (можна запропонувати свою,
з дозволу викладача) — [Project/Semester_topics.md](Project/Semester_topics.md). Блоки:

| Блок | Теми |
|---|---|
| Етика й доброчесність | Codes of Conduct and Professional Ethics · Ethical Values and Professional Responsibility · Academic Integrity and Academic Honesty · Plagiarism, Copyright and Intellectual Property |
| Наука і суспільство | Science, Technology and Society · Scientific Responsibility and the Social Impact of Research |
| Методи дослідження | Research Methods · Quantitative / Qualitative / Mixed-methods · Experimental and descriptive · Case studies · Surveys and interviews · Sampling · Data Collection and Data Analysis · Evaluating Academic and Electronic Sources |
| Технології й дані | Information, Technology and Data Security |
| Навчання й особистість | Education, Social Interaction and Learning · Self-Identity, Self-Esteem and Personal Development · Academic Achievement and Professional Development |
| Мова | Professional and Academic Vocabulary · English Grammar for Academic and Professional Communication (часи, present perfect, тривалі форми, пасив, модальні, умовні, узгодження) |

## Лабораторні

Лаб нема. Замість них — **презентація на семестр** (`Project/`).

**Тема Дениса (обрав 2026-09-24):** *Why LLMs are slow and expensive — and how engineers make them 10× cheaper* — **З 2026-11-07 презентація лише про швидкість:** «Why Are LLMs Slow? …and how engineers make them faster» (Денис).
інференс LLM у продакшні: prefill vs decode (decode впирається в пропускну здатність пам'яті), KV-cache,
PagedAttention і continuous batching (vLLM), квантизація (FP16 → INT8 → INT4, GPTQ/AWQ), speculative decoding.
Хук: «Why does ChatGPT type word by word — and why does it cost OpenAI millions a day?» Слайд із графіком —
власний бенчмарк: одна модель у FP16 / INT8 / INT4 → пам'ять, токени/с, якість. Обрано як практичну інженерну
тему (Денис — junior AI/ML engineer; дослідницькі теми на кшталт interpretability відкинув).
Мапа індустрії, список топіків і структура слайдів — [Project/Outline.md](Project/Outline.md) (набросок).

Вимоги дослівно:

- 8–10 слайдів у PowerPoint / Google Slides / Keynote: з них 5–6 інформаційних + 1 із графіком концепції
  (титулка, «thank you», Q&A і картинки в цей рахунок не входять)
- виступ 6–8 хвилин + питання; усе англійською, академічна лексика, кліше з `EN_Presentation_Language`
- візуал: щонайменше одна таблиця або діаграма; графіка/схема за потреби
- структура: вступ (тема, план, що слухач винесе) → основна частина (одна ідея на слайд) → висновок
- **Оцінювання (15 балів):** граматика 3 · структура 3 · зміст 3 · подача 2 · presentation language 2 · візуал 1 · дизайн слайдів 1

## Лекції

Джерело правди — `Lectures/Valid/`. Назви — `EN_<тема>_<що>`, поруч `.md` з дослівним текстом для пошуку.

| Файл | Що це |
|---|---|
| `EN_1_Scientific_Method.pdf` | Theme 1 «Introduction. Scientific method»: словник (observation, hypothesis, data, analysis, conclusion…), текст про науковий метод, вправи |
| `EN_Presentation_Classical_Model.pdf` | 1 сторінка, Task 1: означення презентації та її класична модель — організація інформації, подача, мова |
| `EN_Presentation_Language.pdf` | банк кліше: структура виступу, відкриття, привернення уваги, переходи, висновок |

Номер теми стоїть лише в першому файлі; два «presentation»-файли номера не мають — найімовірніше це тема 2
(Денис казав 2026-09-21 про «матеріали за лекції 1 і 2»), але прямо це ніде не написано.

## Домашні завдання

`Homework/` — щотижневі воркшити «AI in Focus» (Денис отримав 2026-10-02): PDF + `.md` з текстом.
Week 1 — «Why Do Language Models Hallucinate?» (C1): читання, сортування тверджень S/H/O,
сортування причин/рішень/«не згадано», письмова відповідь 3–4 речення.

## Нотатки

_Сюди пишемо все, що Денис розповідає по предмету._
