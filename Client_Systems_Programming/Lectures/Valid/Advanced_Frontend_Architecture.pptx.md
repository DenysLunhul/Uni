# Advanced_Frontend_Architecture

OCR слайдів · 2026-10-31 · дослівний текст з картинок, можливі помилки розпізнавання

---

## Слайд 1

Розширена архітектура фронтенду: Від монолітів до мікросистем
SSR/SSG, Мета-фреймворки, Server Components та Мікрофронтенди (Інженерний рівень)
Component Library
Widget coeponents
State Management
- Cllent-Side Rendering (CSR)
- Interactivity
NoduLar CLient
Inter face
API Requests
Coeponent
Syuchronization
Server Infrastructure
& Backend Logic
183.
a one tafoces
Data Flow
Core Loyer
Ricrossrrines
Cooponent
Synchronization
Databese Grid
& Data Storage
Botoñoco Grid
SH/ROGUL
Septems
Optieizad Perforeance: 988
Latency: <18es
Scalahility: Righ
Optiaized Performance: 956
Latenty: <1Bas
Scalakility: High
Mi Gemini Notebook

## Слайд 2

Сьогодні: Гібридні Архітектури
Мета-фреймворки, ізольовані компоненти
2000-нi/2010-тi: Single Page Applications
React, Angular (AJAX та ваккий клієнт)
Кінець 90-х: Серверні Скрипти
CGI, PHP, JSP (Генерація HTML на льоту)
1990-ті: Статичний Веб
Тільки HTML, директорії на сервері
Ключовий інсайт
Ключовий інсайт: Архітектура
розвивається по спіралі.
Кожне нове
покоління вирішує проблеми
попереднього, але створює власні
технічні борги, змувуючи нас
балансувати між клієнтом та
сервером.
Ai Gemini Notebook

## Слайд 3

330
280
Клієнт
(Браузер)
Створює НТТР GET запит
Еволюція запитів:
Діаглюція запитів:
XMLHttpRequest (XHR) -
Використовує події та колбеки.
function (n() {
var (aueck {
function() {
callback () {
return J;
}
760
Мережа: НТТР
Відповідь
700
Повернення HTML/JSON
зі статус-кодом (200 ОК, 404)
Fetch API
Fetch API - Сучасний підхід.
Працює через ланцюжки Promise,
використовує абстракції Headers, Request.
Скасовується через AbortController.
Promise
→ Promise
Request
AbortController
280
Сервер
Сервер
Pattern Matching URL
та обробка логіки
База даних
Вилучення даних
Ail Gemini Notebook

## Слайд 4

Клієнт
JS Логіка,
Маршрутизація,
DOM Маніпуляції
1
Браузер завантажує
мінімальний пустий
<div>.
Парадигма CSR (SPA)
Парадигма CSR (SPA)
Дані замість HTML: Важке навантаження
переноситься на браузер
Web
Server
Тільки JSON
2
1g,6
JavaScript повністю
бере на себе рендеринг
та маршрутизацію.
"user": {
"id": 42,
"username': "archi_dev",
"email": "dev@example.com",
"profile": {
"fulLName": "Архітектор Систем",
"avatarUrl": */images/avatars/archi_dev.png",
"location": "Київ, Україна"
"preferences": 1
"theme":
"dark"
"notifications": {
"email": true,
"push": false
},
"LastLogin": "2023-10-2714: 30: 08Z",
"roles": ["admin",
"developer"]
"meta": {
"apiVersion":
"v2"
"serverTime": "2023-10-27T14:35:12Z"
3
Асинхронний обмін
даними (AJAX/Fetch)
відбувається без
перезавантаження
сторінки.
Mi Gemini Notebook

## Слайд 5

Ціна SPA: Біологічний ліміт Event Loop
CYCLE TIME -60Hz
X
Page Unresponsive
Гігантська Макротаска
Заморожений Інтерфейс
JS Bundle
(10MB+)
BLOCKING: ~500ms+
Парсинг та виконання великого
JS-бандлу (SPA) блокуе единий потік
браузера.
FROZEN
Macrotasks
parsing seripis, settimeout
2. Microtasks
Promise. then - ekecutes
prior to rendering
CYCLE TIME -60Hz
FPS: 0
Поки двигун зайнятий макротаскою,
рендеринг повністю зупиняється.
Інтерфейс не реагуе на дії користувача.
JS Bundle
(10MB+)
MIN DELAY: -4ms→
Chunk 1
Chunk 2
Chunk N
Вимушений Chunking
Навіть нульовий setTimeout () має
затримку - 4ms, що змушуе інженерів
штучно розбивати важкі обчислення
на частини.
3. Render Cycle
DOM painting
PRIORITY QUEUE
Mi Gemini Notebook

## Слайд 6

CSR / SPA Завантаження
Ціна CSR: Блокування Рендерингу та SEO Ризики
FCP (First Contentful Paint)
Користувач бачить порожній екран
секундами, очікуючи завантаження JS
TTI
(Time to Interactive)
27ms
Download JS
Parse JS
Execute JS
•
50ms
Користувач бачить порожній
екран секундами, очікуючи
завантаження JS.
60°
<div id=" root'></divs
SEO Штрафи:
Пошукові роботи часто не
чекають виконання JS,
індексуючи порожню
сторінку.
Mi Gemini Notebook

## Слайд 7

SSR (Server-Side Rendering)
НТТР Запит
Сервер виконує логіку/
Звертається до БД
«ВОСТТРЕ
<HTML
Генерує повний HTML
Відправляє у Браузер
Генерація на КОЖЕН запит.
Оптимально для високодинамічних даних.
Створює постійне навантаження на сервер.
SSG (Static Site Generation)
Build Time (CI/CD)
Виконання логіки/БД
Генерація.html файлів
Публікація на CDN
CDN
Браузер миттєво
отримує файл
Генерація ПІД ЧАС ЗБІРКИ.
Максимальна швидкість віддачі, нульове
навантаження на сервер, але дані можуть застаріти.
Mi Gemini Notebook

## Слайд 8

ISR: Гібридний Міст (Incremental Static Regeneration)
НТТР Запит
НТТР Запит
Користувач 1
Застаріла версія (Stale)
(тимстамр 2021-05-13:32:000)
CDN node
Користувач 2
Нова згенерована версія
(секондс латер)
(тимстамр 2021-05-13:3042:000)
Фонова регенерація
(Background Rebuild)
Сервер
Стратегія Stale-while-revalidate:
Дозволяє оновлювати статичні сторінки після збірки без повної перебудови всього сайту. Користувач миттєво
отримує кеш, поки сервер оновлює дані у фоновому режимі.
Mi Gemini Notebook

## Слайд 9

Phase 1
Анатомія Гідратації (Hydration)
Phase 2
Phase 3
Згенерований HTML
(Швидкий FCP, але абсолютно
"мертвий" та неінтерактивний)
→ Процес Гідратації
(JavaScript завантажується
Event Listeners i State
та прикріплює
до вузлів)
Інтерактивний DOM
(Досягнення ТТІ - інтерфейс
готовий до взаємодії)
Mi Gemini Notebook

## Слайд 10

Зворотна сторона: Зловісна долина (Hydration Overhead)
SSR + Hydration Завантаження
Зловісна долина (Uncanny Valley)
Oms
FCP
(HTML відображено)
TTI
(Події прикріплено)
Ілюзія готовності
Користувач бачить кнопки інтерфейсу
завдяки SSR, але натискання на них
нічого не робить, поки не
завершиться гігантська макротаска
завантаження та парсингу JS.
Подвійне навантаження
Логіка рендерингу додатку
виконується двічі: спочатку на
сервері для генерації HTML, а
потім повністю дублюється на
клієнті для побудови Virtual DOM.
-
HTML
Mi Gemini Notebook

## Слайд 11

Матриця прийняття архітектурних рішень
Метрика
FCP
(Перший екран)
TTI
(Інтерактивність)
SEO
Навантаження
на сервер
Актуальність
даних
CSR (Клієнт)
Поганий
Відмінний
SSR (Сервер)
Відмінний
Поганий
(Hydration)
Відмінне
SSG (Статика)
Найкращий
ISR (Гібрид)
Найкращий
Середній
Погане
Низьке
Відмінне
Середній
Відмінне
Дуже високе
Абсолютна
Абсолютна
Нульове
Застарілі
(Потрібен білд)
Низьке
Актуальні із
затримкою
A Gemini Notebook

## Слайд 12

Епоха Мета-фреймворків: Оркестрація рендерингу
_/about
SSG Engine
Генерується один раз під час збірки.
3E→L
/ dashboard
CSR Engine
Рендериться виключно на клієнті.
Мета-фреймворк
(Next.js / Nuxt.js)
Гібридний рендеринг: Мета-фреймворки звільняють від
необхідності обирати одну архітектуру для всього додатку.
Вони дозволяють комбінувати SSR, SSG та CSR на рівні окремих
маршрутів (сторінок) з коробки.
/product/ [idi
SSR/ISR Engine
Динамічна генерація на вимогу.
Mil Gemini Notebook

## Слайд 13

Зсув парадигми: React Server Components (RSC)
Традиційний React Component
React Server Component (RSC)
import moment from 'moment';
import moment from 'moment';
SERVER
BUNDLE
50
Zero-Bundle Size
(0 KB)
BUNDLE
moment.js
dependencies
*1>3
→
JSON/
Virtual
DOM UI
Всі залежності (як важкі бібліотеки
дат) упаковуються в бандл і
завантажуються браузером.
Збільшується час FCP та гідратації.
Виконується ексклюзивно на сервері.
Код та залежності ніколи не потрапляють
у браузер. На кліент відправляється лише
готовий серіалізований UI.
All Gemini Notebook

## Слайд 14

Islands Architecture: Відмова
від монолітної гідратації
Острів 2:
Image Carousel
(Vue)
Острів 1:
Header
(React)
Острів 3:
Buy Button
(Svelte)
Статичне море
(HTML без JS)
Astro ta Islands
Architecture:
Замість того, щоб
гідратувати всю сторінку
зверху донизу,
архітектура островів
завантажує JS виключно
для окремих інтерактивних
компонентів.
Кожен "острів"
гідратується незалежно.
Ви навіть можете
комбінувати різні
фреймворки на одній
сторінці без конфліктів.
Mi Gemini Notebook

## Слайд 15

Організаційне масштабування: Проблема Моноліту
Жорстка звʼязність:
Логіка, стан та презентація
повністю заплутані.
BETT ALCOK ADA
Пляшкове горлечко CI/CD:
Помилка однієї команди
валить весь реліз.
CORALETIL SL BOX DET
CL DO BNTTLEREES
Технологічна стагнація:
Неможливо оновити стек
інструментів частинами.
Merge Conflicts:
Коли понад 50 розробників
працюють над одним SPA,
розгортання стає кошмаром.
Mi Gemini Notebook

## Слайд 16

Мікрофронтенди (Microfrontends Architecture)
Remote 1:
Команда Каталогу
Remote 2:
Команда Чекауту
Remote 3:
Команда Профілю
1690
+ 60.
Гост-додаток
(Host / Shell)
Екстраполяція ідей бекенд-мікросервісів: Кожна команда має впасний репозиторій, незалежний
CI/CD пайплайн і розгортає свій шматок інтерфейсу незалежно від Host-додатка. Система
збирається воедино безпосередньо в браузері користувача.
Mi Gemini Notebook

## Слайд 17

Реалізація Runtime-інтеграції: Module Federation
Dynamic Import
ON THE FLY
Сховище Host-додатка
(Webpack 5 / Vite)
Сховище Remote додатка
(Каталог)
Спільні залежності (Shared Dependencies)
Request: react v18.2.0
Request: react v18.2.0
Браузер
Single DownLoad: react v18.2.0* (Deduplicated, No Bloat)
Module Federation дозволяє додатку динамічно імпортувати скомпільований код з іншого додатка
лід час виконання (Runtime Integration). Спільні бібліотеки завантажуються лише один раз.
Mi Gemini Notebook

## Слайд 18

Матриця масштабування: Моноліт vs Мікрофронтенди
109|+
Властивість
Швидкість CI/CD
(Розгортання)
Ізоляція помилок
Монолітний Фронтенд
Повільний
(Спільний репозиторій)
Спільна
(Одна помилка валить
додаток)
Єдиний зафіксований
стек
Незалежність стеку
технологій
Складність
інфраструктури
(Governance)
Проста
(Одна збірка)
Мікрофронтенди
Швидкий
(Незалежний для
кожної команди)
Ізольована
(Падає лише Remote-
модуль)
Можливість міксувати
фреймворки
Екстремально висока
(Оркестрація версій)
500
Mi Gemini Notebook

## Слайд 19

Автоматизація якості: Тестування
складних систем
Manual QA
E2E Testing
(Cypress / Playwright)
- Фокус на інтеграції
Unit / Component
(Vitest / React Testing Library)
- Фокус на ізоляції
Чому Е2Е стає критичним?
У мікрофронтендах юніт-тести
гарантують лише те, що окремий
Remote працює в ізоляції.
Тільки Е2Е тести можуть
гарантувати, що Host і всі Remotes
успішно зʼєдналися в Runtime,
а гідратація Server Components
пройшла без блокування Event
Loop.
-13000
11300
1160฿
Mi Gemini Notebook

## Слайд 20

Механіка Е2Е: Як Playwright бачить гідратацію
FCP
Hydration
DalO
Promise
resolutions
Можливості сучасного E2E:
Сучасні фреймворки не просто
клікають наосліп.
Вони імітують справжній
браузер, очікують
завершення гідратації та
розвʼязання мікротасок
(Promise resolutions).
Вони здатні мокати (оск)
відповіді REST API або
GraphQL, щоб тестувати UI
незалежно від стабільності
бекенду.
Запит HTML ->
Отримання SSR
розмітки (FCP).
Завантаження
JS
бандлів ->
Hydration phase.
Очікування
'networkidle
або резолву
мікротасок.
Клік
Інтеракція.
All Gemini Notebook

## Слайд 21

Синтез: Мистецтво розміщення обчислень
Server:
SSR, RSC,
Build-time
generation
Browser/Client:
CSR, Hydration,
Interactions
- 11055
< 1180)
Сучасна розширена архітектура - це не вибір "клієнт чи сервер". Це хірургічно точний
інструментарій, що дозволяє розміщувати обчислення саме там, де вони найбільш ефективні.
Інженерія - це компроміси. Знайте свої метрики, розумійте справжню ціну інструменту
і будуйте системи, що поважають час користувача та масштабують вашу команду.
Mi Gemini Notebook
