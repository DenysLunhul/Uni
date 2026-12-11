# Програмування клієнтських систем (ПКС)

Оновлено: 2026-10-10 · джерело: PDF-лекції з `~/Downloads` (Денис поклав 2026-10-10), текст — OCR слайдів · що зробити — [TODO.md](TODO.md)

## Загальне

Окремої папки предмета до 2026-10-10 не було: `Client_Systems/` — це командний git-репозиторій проєкту (не особисті матеріали).
Лекції лежать тут, поза командним репо. Викладач, бали й форма контролю — _не записано_.

## Програма курсу

За змістом лекцій (слайди — зі згенерованих NotebookLM/Gemini презентацій): як працює веб (клієнт-сервер, HTTP, REST, статус-коди,
stateless, cookies, storage); шлях рендерингу (DOM, CSSOM, reflow/repaint); DOM і BOM; події й продуктивність DOM, Virtual DOM;
Event Loop, Promise, async/await, fetch, JSON, WebSockets, SSE; еволюція фронтенд- і бекенд-архітектур (SPA, фреймворки, REST/SOAP/GraphQL);
HTML5 і CSS3 (семантика, box model, Flexbox/Grid, mobile-first).

## Лабораторні

Варіантів нема: умова однакова для всіх. Методички лаб 1–2 Денис завантажив з ВНС 2026-12-05; поруч із PDF — `.md` з текстом. Рішення й звіт — у `README.md` теки лаби.

| # | Варіант | Папка | Тема | Бали |
|---|---|---|---|---|
| 1 | — | [Labs/Lab_1](Labs/Lab_1/) | HTTP і REST API: DevTools Network, cURL-запити GET/POST/PUT/DELETE до jsonplaceholder.typicode.com, імітація мобільного клієнта (User-Agent, токен) та IoT-сенсора; звіт PDF/DOCX із титулкою, запитами, статус-кодами, скріншотами й відповідями на 4 контрольні | _не вказано_ |
| 2 | — | [Labs/Lab_2](Labs/Lab_2/) | HTML5 і CSS3: семантичний каркас, форма реєстрації з валідацією HTML5, Flexbox (nav) і Grid (макет), media query від 768px; звіт — `index.html`, `styles.css`, скріншоти мобільного й десктопного вигляду, відповіді на 5 контрольних | _не вказано_ |

Раніше лабою 1 вважались макети MVP «Voicy Mobile» (командна): `Client_Systems/Lab_1/Voicy Mobile.pdf`, не закомічена.
Командний проєкт VNS — застосунок у `Client_Systems` (Денис, 2026-11-28); контекст — [Project_Context.md](Project_Context.md).

**Проєкт курсу** (Денис, 2026-10-24): команда переробляє **ВНС** Львівської політехніки — у ВНС поганий дизайн, вона неюзабельна й не має інтеграції з ШІ.
Зведення проєкту з матеріалів БА — [Project_Context.md](Project_Context.md). Це не «Voicy»: документація в командному репо `Client_Systems/docs/` описує вебзастосунок «запис лекції → конспект», тож розходиться з цим (чи застаріла — _з'ясувати_).

## Лекції

Джерело правди — `Lectures/Valid/`. PDF — слайди **картинками без текстового шару**, тому поруч лежить `.md` з **OCR** (macOS Vision):
текст у ньому з можливими помилками розпізнавання, за точним записом — PDF.

| Файл | Слайдів | Про що |
|---|---|---|
| `Modern_Client_Architecture.pdf` | 15 | HTML5, форми, CSS3, каскад, box model, Flexbox/Grid, mobile-first (лекція 3) |
| `Web_Architecture_Blueprints.pptx.pdf` | 15 | клієнт-сервер, URL, HTTP, REST/CRUD, статус-коди, критичний шлях рендерингу, stateless, client storage |
| `Web_Architecture_Blueprints (1).pdf` | 13 | передача даних, stateless, сесії й cookies, HTTP response, масштабування, REST, Express, Fetch, DevTools |
| `Web_Architecture_Evolution.pptx.pdf` | 14 | еволюція фронтенда (статика → SPA → фреймворки), бекенда, API (REST, SOAP, GraphQL) |
| `Об_єктні_моделі_браузера_DOM_та_BOM.pptx.pdf` | 14 | BOM, DOM, типи вузлів, пошук і навігація, створення й зміна елементів |
| `Архітектура_подій_у_браузері_та_продуктивність_DOM.pptx.pdf` | 15 | життєвий цикл події, делегування, rendering pipeline, reflow/repaint, layout thrashing, Virtual DOM (лекція 4.2) |
| `Асинхронний_JavaScript_та_мережева_взаємодія.pptx (1).pdf` | 22 | Event Loop, callbacks/Promise/async-await, XHR і Fetch, JSON, SPA, WebSockets, SSE |
| `Modern_Frontend_Architecture.pptx.pdf` | 15 | сучасна архітектура фронтенду: MPA проти SPA, client-side routing, компонентний підхід (props і state), локальний і глобальний стан, односпрямований потік даних, XHR і Fetch, Event Loop, code splitting і lazy loading (Денис, 2026-10-31) |
| `Advanced_Frontend_Architecture.pptx.pdf` | 21 | розширена архітектура: CSR / SSR / ISR, hydration, мета-фреймворки, React Server Components, Islands, мікрофронтенди й Module Federation, тестування E2E (Playwright) (Денис, 2026-10-31) |

## Нотатки

Файли з однаковими назвами в `Downloads` виявились різними лекціями (різний розмір і кількість сторінок), тому лежать усі (Денис, 2026-10-10).
