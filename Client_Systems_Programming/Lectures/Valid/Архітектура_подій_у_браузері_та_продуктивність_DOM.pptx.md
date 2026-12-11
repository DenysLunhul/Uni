# Архітектура_подій_у_браузері_та_продуктивність_DOM.pptx

OCR слайдів · 2026-10-10 · дослівний текст з картинок, можливі помилки розпізнавання

---

## Слайд 1

КУРС: ПРОГРАМУВАННЯ КЛІЄНТСЬКИХ СИСТЕМ | ЛЕКЦІЯ 4.2
АРХІТЕКТУРА ПОДІЙ У БРАУЗЕРІ
ТА ПРОДУКТИВНІСТЬ DOM
Від базових механізмів Vanilla JS до архітектури сучасних фреймворків.
Mi Gemini Notebook

## Слайд 2

Зміна парадигми: Ера Single Page Applications (SPA)
Статичний Web
Single Page Applications (SPA)
HTML
00
JavaScript
Engine
790)
Initial Payload
(HTML/CSS/JS/Assets)
HTML
HITML
nolo
<1>
HTML
Сервер генерує нову HTML-сторінку
для кожної дії.
DOM
JavaScript завантажується один раз і динамічно оновлює
інтерфейс без перезавантаження. Джерело проблеми:
Вся логіка та рендеринг відбуваються на клієнті.
Правило Nº1 у SPA: Маніпуляції з DOM - це найвужче місце продуктивності. Щоб створювати швидкі додатки,
ми повинні зрозуміти, як ми взаємодіємо з DOM (Події) і як він на це реагує (Рендеринг).
Mi Gemini Notebook

## Слайд 3

Частина 1: Від натискання до реакції
Архітектура подій: addEventListener
та Життєвий цикл події
mi Gemini Notebook

## Слайд 4

Життєвий цикл події (The Event Lifecycle)
Window
Document
1. Capturing Phase (Фаза
перехоплення): Сигнал
спускається від кореня
до цільового елемента.
(Код: {capture: true))
‹body>
3. Bubbling Phase (Фаза
спливання): Сигнал
піднімається назад
до кореня DOM-дерева.
(Поведінка за замовчуванням).
<div>
<button>
2. Target Phase (Цільова фаза):
Сигнал досягає елемента, з яким
відбулася взаємодія.
Mil Gemini Notebook

## Слайд 5

Синтез: Делегування подій (Event Delegation)
Наївний підхід
<ul>
Оптимізований підхід
<ul>
<i>
<|i>
<li>
<li>
<i>
<li>
<i>
<i>
<|>
<li>
<i>
<i>
<li>
‹li>
<li>
<i>
<|>
<i>
<i>
<i>
<li> < li>
<|i>
< li>
<li>
••• ‹li>
<li>
<|i>
<|i>
<li>
< i>
<li>
<li>
<li>
<li>
<li>
document. querySelectorAl]( li ).forEach(item => {
item. addEventListener ('click', processData);
}) :
document. queryselector 'ul'). addEventListener(' click", (e) => 1
if (e. target. tagName === 'LI') processData (e) ;
)) :
Ml Gemini Notebook

## Слайд 6

Діагностична матриця: Управління подіями
Метод
event. preventDefault ()
Що він блокує?
Стандартну поведінку
браузера (напр., відправку
форми, перехід за
посиланням, чекбокс).
Що він дозволяє?
Фази події (перехоплення та
спливання) продовжуються
нормально.
event. stopPropagation ()
Подальший рух події по
DOM-дереву (зупиняє
спливання або
перехоплення).
Стандартна поведінка
браузера на поточному
елементі все ще
виконається (якщо не
викликано preventDefault).
Mi Gemini Notebook

## Слайд 7

Частина 2: Прихована
ціна маніпуляцій
Продуктивність DOM, Reflow, Repaint та Пакетне оновлення
Пакетне оновлення
DOM та Рендеринг (Повільно / Дорого)
Mil Gemini Notebook

## Слайд 8

Конвеєр рендерингу браузера (Rendering Pipeline)
JavaScript
Style
Layout
Paint
Composite
• Коли JS торкається DOM, браузер змушений працювати.
- DOM та CSSOM обʼєднуються у Render Tree.
- Layout (Геометрія): Розрахунок розмірів та позицій кожного
елемента.
- Paint (Малювання): Заповнення пікселів (кольори, тіні).
Takeaway: Будь-яка зміна в DOM запускає цей конвеєр заново. Наша
мета — мінімізувати кількість запусків.
i Gemini Notebook

## Слайд 9

Reflow (Layout) проти Repaint
Reflow
(Layout)
Cost Meter
Repaint
Cost Meter
DUZER
MEDIUM
СЕРЕ ДНЬО •
MAX
Cost Meter
Cost Meter
Trigger:
Зміна геометрії (width, height, margin,
додавання/видалення вузлів).
Impact:
Викликає ланцюгову реакцію. Браузер
перераховує позицію батьківських і
дочірніх елементів.
Cost:
Дуже високо.
Trigger:
Зміна візуальних стилів (color,
opacity, visibility, background).
Impact:
Елемент перемальовується без зміни
макета сторінки.
Cost:
Середньо (дешевше, але все ще має ціну).
Mi Gemini Notebook

## Слайд 10

Антипатерн: Layout Thrashing
!
I avant
avalit
Composite
// Читання та запис у циклі (Катастрофа продуктивності)
const boxes = document.querySelectorAll('.box');
for (let i = 0; i < boxes length; i++) {
const currentWidth = boxes(i].offsetWidth; // Read (Forced Layout)
xes i] style. width = currentWidth + 10 + px'; // Write (Invalidates Layout)
JavaScript
Style
Lavout
Layout
Layout
Paint
Composite
Layout Thrashing виникає, коли ви змушуєте
браузер синхронно перераховувати макет
(Layout) кілька разів в межах одного кадру
(frame). Браузер не може оптимізувати ці
зміни.
Mi Gemini Notebook

## Слайд 11

Рішення Vanilla JS: DocumentFragment
DocumentFragment
1 Reflow замість 1000
Zone 1: Memory (JavaScript)
Zone 2: Real DOM
const fragment = document.createDocumentFragment();
for (let i = 0; i < 1000; i++) {
const li = document.createElement('li');
li. textContent =
'Item ${i}
fragment. appendChild(li); // Зміни лише в памʼяті (JS)
document. querySelector(' ul'). appendChild(fragment); // 1 Reflow замість 1000
Оптимізація через пакетне оновлення (Batching). DocumentFragment - це легковаговий
контейнер памʼяті, який існує поза основним DOM.
Ml Gemini Notebook

## Слайд 12

Частина 3: Еволюція
фреймворків
Абстракція складності: Вступ
до Virtual DOM (React / Vue)
Синергія (Автоматизована продуктивність)
Mi Gemini Notebook

## Слайд 13

Чому існують фреймворки? (The Abstraction)
The Problem
The Solution
Ручне пакетування
(DocumentFragment)
Річні
RefLows
Component A
Component B
Component C
Component D
Component E
Big Ball of Mud
(Vanilla SPA)
Component
Architecture
Component E
Component F
Component G
Ручне пакетування
(DocumentFragment)
Тисячі
делегованих
подій
Керування Reflows, ручне пакетне оновлення DOM
(DocumentFragment) та делегування тисяч подій стають
непідтримуваними у гігантських SPA. Логіка перетворюється
на велику грудку бруду, сильно зв'язану з HTML.
Сучасні фреймворки (React, Vue, Angular) були створені
не просто заради "зручного синтаксису". Це
автоматизовані двигуни продуктивності, які інкапсулюють
ці ручні оптимізації всередині компонентів.
Контекст: Згідно зі Стенфордською філософією, ми вивчаємо Vanilla 35, щоб зрозуміти проблему, перш ніж переходити до абстракції.
Mi Gemini Notebook

## Слайд 14

Концептуальна модель: Як працює Virtual DOM
State
Change
Update
Virtual DOM
Minimal
Update
Real DOM
Diffing Algorithm
Virtual DOM - це легковагова JavaScript-копія реального DOM.
Метафора: VDOM - це генеральна репетиція', Real DOM - це 'живий виступ.
Крок 1: При зміні даних React/Vue створює нове VDOM-дерево.
Крок 2 (Diffing): Фреймворк математично обчислює мінімальну різницю між старим і новим VDOM.
Крок 3 (Reconciliation): Фреймворк автоматично застосовує лише необхідні зміни до реального DOM однією
пакетною транзакцією (зводячи Reflow до мінімуму).
^i Gemini Notebook

## Слайд 15

СИНТЕЗ
Золоте правило клієнтських систем
клієнтських систем
JavaScript - швидкий. DOM - повільний.
Делегуйте події. Пакетуйте оновлення.
Торкайтеся реального DOM якомога рідше.
Mi Gemini Notebook
