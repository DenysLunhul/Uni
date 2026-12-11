# Асинхронний_JavaScript_та_мережева_взаємодія.pptx (1)

OCR слайдів · 2026-10-10 · дослівний текст з картинок, можливі помилки розпізнавання

---

## Слайд 1

Асинхронний JavaScript та Мережева Взаємодія
Двигун JS
Мережа
Реальний час
Mi Gemini Notebook

## Слайд 2

1. Як працює Event Loop в JavaScript - Event Loop (цикл подій) та асинхронне програмування виділяються як
ключова концепція виконання JavaScript на клієнті.
Асинхронна модель: Дозволяє виконувати мережеві запити та обробку даних у фоновому режимі без
завісання інтерфейсу користувача.
Обробка подій: На відміну від синхронного завантаження нових HTML-сторінок, асинхронний JavaScript
надсилає повідомлення на сервер, приймає відповіді та динамічно оновлює елементи DOM.
2. Асинхронні запити та концепція async/await - концепція взаємодії клієнта з веб-серверами через API-
ендпоінти.
Мережеві запити: Запити надсилаються за визначеним URL (наприклад, /api/v1/users) із застосуванням
безстанових (stateless) НТТР-методів (GET, POST, PUT, DELETE).
Робота з даними: Отримані дані (найчастіше у форматі JSON) обробляються скриптами на клієнті для
підтримки чутливості Single Page Applications (SPA).
3. Порівняння Fetch API та XMLHttpRequest (AJAX)
Параметр
XMLHttpRequest (AJAX) vs Fetch API
Ера та призначення - Класична технологія асинхронної взаємодії (AJAX — Asynchronous JavaScript and XML)
ІІ/ Сучасний стандартний Web API для здійснення мережевих запитів.
Синтаксис - Базується на подіях та обʼєктах XMLHttpRequest для передачі запитів. ІІ/ Використовує лаконічний
функціональний синтаксис (наприклад, fetch('https://../api/v1/users')).
Формат даних - Початково розроблявся для XML та тексту, зараз частіше використовує JSON. III Інтегрований
із сучасними структурами даних та JSON.
Контекст застосування - Використовувався у перших SPA-рішеннях (наприклад, Gmail чи jQuery). !!! Є базовим
інструментом у сучасній розробці на чистому JS та фреймворках.

## Слайд 3

Проблема однопотоковості:
Зависання Інтерфейсу (UI Freeze)
Синхронний код
(Важкі обчислення)
3636
Click Events
(Події користувача)
Ul Render
(Оновлення екрану)
Network
(Мережеві запити)
Оскільки JavaScript має лише один потік виконання (Single Thread), будь-яке довготривале
завдання повністю паралізує браузер. Нам потрібен спосіб відкладати важку роботу.
завдання повністю паралізує браузер. Нам потрібен спосіб відкладати важку роботу.
^ Gemini Notebook

## Слайд 4

Анатомія Двигуна:
Стек Викликів (Call Stack)
- к* X
function fetchData() {
/ запит даних
LIFO
}
fetchData()
function main() {
fetchData(); -
LIFO
main(); •
main()
M Gemini Notebook

## Слайд 5

Диспетчер Системи:
Цикл Подій (Event Loop)
fetchData()
main()
Call Stack
Event
Loop
Web APls (Зовнішній світ)
Таймери, DOM події, Мережа.
Відкладені завдання 'пакуються' тут.
((***))
Правило Event Loop: Якщо Call Stack порожній — взяти
перший пакунок з Task Queue і помістити його в стек.
Task Queue
(Черга Завдань)
Ml Gemini Notebook

## Слайд 6

VIP
Матриця Пріоритетів:
Macrotasks проти Microtasks
Microtask
V-4 4
Microtask
000 0
Standard
Macrotask
Event
Loop
O
Ознака
Джерело
Метафора
Пріоритет
Microtasks (VIP Конвеєр)
Promise.then, queueMicrotask
Експрес-курʼєр
(доставляється негайно)
ВИСОКИЙ
(Очищається вся черга перед переходом далі)
Macrotasks (Стандартний Конвеєр)
setTimeout, setinterval, 1/0, Ul
Стандартний вантаж
(чекає наступного циклу)
НИЗЬКИЙ
(Береться лише один таск за ітерацію)
Mi Gemini Notebook

## Слайд 7

Антипатерн Минулого:
Сходи Приреченості (Callback Hell)
Pyramid of Doom:
getUser (id, function(user) {-
Складність читання та підтримки
getProfile(user, function(profile) {
getPosts(profile, function(posts) {
Inversion of Control:
Втрата контролю
над стороннім кодом
render posts, function) {
// Ми втрачаємо контроль. • •
3);
3) ;
!
Дублювання: Обробку помилок
треба писати на кожному рівні
}) ;
});
Mi Gemini Notebook

## Слайд 8

Еволюція Контролю:
Promise State Machine
Тригерить
then(value)
→ →
Fulfilled
(Успіх)
Pending
(У дорозі:
Операція триває)
finally(
(Загальна зона:
Очищення ресурсів)
Rejected
(Помилка)
Тригерить
•catcherror)
Ключова перевага: Лінійність (Chaining) замість глибокої вкладеності (Nesting).
Mi Gemini Notebook

## Слайд 9

Сучасний Стандарт:
Async / Await a Try / Catch
async function displayUserData 0) {
await призупиняє виконання цієї
функції, звільняючи Call Stack
для інших завдань.
try {
const user = await fetchUser();
const posts = await fetchPosts (user.id);
renderUI (posts);
- Лінійний потік (візуально як синхронний код)
} catch (error) {
showErrorState(error);
Єдине місце для перехоплення
ВСІХ ПОМИЛОК
(Мережевих або Синтаксичних)
Mi Gemini Notebook

## Слайд 10

Клієнт
(Браузер / Замовник)
Глобальний Масштаб:
Клієнт-Серверна Архітектура
Сервер
(Кухня)
Request (HTTP)
Response (HTML/JSON)
База
Даних
(Склад)
Формує запит, чекає.
Обробляє логіку,
взаємодіє з БД.
Ключовий принцип: Statelessness (Безстановості). Кожен запит є незалежним.
Сервер не зберігає памʼять про попередні запити між транзакціями.
^ Gemini Natebook

## Слайд 11

Запит (Request)
POST /api/v1/users HTTP/1.1
Host: www.turing.edu
([Порожній рядок] +
("name": "John") 4
Відповідь (Response)
HTTP/1.1 200 OK
Content-Type: application/json
{"id": 42})
Анатомія Мережевого Протоколу:
HTTP Request & Response
Метод (POST) + Endpoint + Версія протоколу
Headers: метадані, авторизація, кукі
Розділювач
Body: корисне навантаження (дані)
Status Code: 200 (Успіх), 404 (Не
знайдено), 500 (Помилка сервера)
Headers
Body
Mi Gemini Notebook

## Слайд 12

Архітектура REST та Словник Даних (CRUD)
POST
NEW
RESOURCE
POST (Create) - Ство-
рення нового ресурсу.
API (Application Programming Interface) -
це узгоджений контракт endpoint-iB,
розроблений backend-інженерами для клієнта.
GET (Read) - Отримання
ресурсу. Безпечний метод.
GET
PUT / PATCH (Update) -
Оновлення існуючого ресурсу.
PUT / PATCH
DELETE
DELETE (Destroy) —
Видалення ресурсу.
Mi Gemini Notebook

## Слайд 13

Еволюція Мережевих Запитів у Коді
Минуле:
XMLHttpRequest
const xhr = new
XMLHttpRequest() ;
xhr .open('GET', url);
xhr.onload = function) {
if (xhr.status === 200) {
const data = JSON.
parse (xhr. responseText);
Перехід:
Fetch + Promises
fetch(url)
.then(res => res. json())
• then(data =>
console. log (data))
• catcherr =>
console.error(err));
Сучасність:
Async / Await
try {
const res = await
fetch(url);
const data = await
res. json();
} catch (err) {
console.error (err);
};
xhr.send();
Громіздко,
Callback Hell
Стисло, але
ланцюжки then()
Максимальна
читабельність
Mi Gemini Notebook

## Слайд 14

Діагностична Матриця: XHR проти Fetch API
Критерій
Базова технологія
Синтаксис
Обробка JSON
Обробка Помилок
XMLHttpRequest (XHR)
Fetch API
Події (Event listeners)
Багатослівний
(Boilerplate)
Ручний JSON.parse()
Проміси (Promises)
Складно відловити
мережеві збої
Лаконічний
(Chaining / Await)
Вбудований метод
•jsoni)
Легко через .catch(), але
вимагає перевірки res.ok
для 404/500
Mi Gemini Notebook

## Слайд 15

Універсальна Мова Мережі: JSON
Строгі правила:
Ключі завжди у
подвійних лапках.
Вкладені обʼєкти
(Складні ієрархії).
"firstName":
"lastName":
"John"
"Smith""
"isAlive": true,
"age": 27,
"address": {
"streetAddress": "21 2nd Street",
"city":
"New York",
"state": "NY"
"postalCode": "10021-3100"
"phoneNumbers": [
"type": "home"
"number": "212'555-1234"
"type": "office"
"number": "646 555-4567"
"children": I],
"spouse": null
Підтримка логічних
типів та чисел без лапок.
Масиви для переліку
однотипних елементів.
JSON (JavaScript Object Notation) - це універсальний текстовий формат. Сервер може
бути написаний на Python або Java, а клієнт на JS. JSON - їхня спільна мова.
Mi Gemini Notebook

## Слайд 16

Динамічний Веб: Single Page Application (SPA)
Традиційний Веб (Multi-Page)
Браузер запитує сторінку
Сервер генерує ВЕСЬ HTML
Сучасний підхід (SPA)
Завантажується порожній
HTML/JS каркас (один раз)
JavaScript працює у фоні
Браузер очищає екран (Білий екран)
Браузер малює нову сторінку з нуля.
fetch() запитує лише дані (JSON)
Оновлюється ЛИШЕ частина екрану
(DOM Manipulation). Без перезавантаження.
Збереження стану та миттєва реакція інтерфейсу.
Mil Gemini Notebook

## Слайд 17

Наступний Рубіж: Проблема Real-Time Web
Клієнт
Сервер
Запит (Request)
Відповідь (Response)
Клієнт
НТТР с односпрямованим
Ініціатором завжди виступає
Клієнт. Сервер не може сам
відправити дані, поки його
не "спитають".
Проблема Polling
("А ми вже приїхали?")
Якщо Клієнт хоче знати про
нове повідомлення, він має
щосекунди надсилати новий
порожній запит.
Сервер
Наслідки
Марнування ресурсів сервера,
перевантаження мережі та
затримки в оновленні даних.
Mil Gemini Notebook

## Слайд 18

Двосторонній Канал: WebSockets
Клієнт
Сервер
10-
•00<
ws!//
протокол
C
•404
Клієнт
Full-Duplex
(Повний Дуплекс):
Дані надсилаються
клієнтом та сервером
одночасно
і незалежно.
Стійке зʼєднання:
Після первинного
НТТР-рукостискання
зʼєднання залишається
відкритим назавжди.
Сервер
Ідеальні Use Cases:
Багатокористувацькі ігри,
спільне редагування
документів (Google Docs), живі
чати з високою частотою обміну.
Mi Gemini Notebook

## Слайд 19

Спрямоване Мовлення: Server-Sent Events (SSE)
Клієнт 1
Клієнт 2
Сервер
Клієнт 3
Simplex
(Односпрямованість):
Сервер постійно пушить
дані клієнту. Клієнт НЕ
може відповідати через
цей самий канал.
Стандартний Транспорт:
Працює поверх звичайного
НТТР, не вимагає
налаштування спеціального
протоколу.
Ідеальні Use Cases:
Стрічка новин (Live Feed),
фінансові біржові тікери
(Live Stock Ticker),
системні сповіщення.
Mi Gemini Notebook

## Слайд 20

The Real-Time Matrix: Вибір Архітектури
Параметр
Напрямок зв'язку
Протокол
Формат Даних
Навантаження
на сервер
Long Polling
Клієнт - Сервер
HTTP
Текст / JSON
Високе
(перевідкриття
зʼєднань)
Ідеальний Use Case
Легасі системи
Server-Sent
Events (SSE)
Сервер - Клієнт
(Simplex)
HTTP
Текст
Низьке
Сповіщення,
Тікери акцій
WebSockets
Двосторонній
(Duplex)
wS://
(Свій протокол)
Бінарні дані
або Текст
Середнє
(підтримка сокетів)
Ігри, чати,
Колаборація
i Gemini Notebook

## Слайд 21

1
Гранд-Синтез: Анатомія Кліку (Кнопка «Лайк»)
DOM
2
Call Stack
3
Network
4
Server
data
container
likePost)
Користувач клікає
Like. Спрацьовує
Web API event.
Render
Функція likePost()
потрапляє в стек.
6
Event Loop
data
container
Виконується fetch()
POST запит.
5 Microtask Queue
data
container
VIP
Fulfilled
Сервер оновлює
Бд, відповідає
HTTP 200 OK.
DOM оновлюється
без перезавантаження
сторінки.
Event Loop пушить колбек
в порожній Call Stack.
Проміс Fulfilled,
колбек стає у VIP-чергу.
Mi Gemini Notebook

## Слайд 22

Архітектура Сучасного Клієнта
Мисліть асинхронно
JavaScript ніколи не чекає. Використовуйте
Event Loop на свою користь, не блокуйте
його важкими синхронними операціями.
Опануйте Async/Await
Це сучасний стандарт індустрії для
написання лінійного, читабельного та
безпечного від помилок коду, що замінив
Callback Hell.
Розумійте транспорт
Fetch, WebSockets або SSE — архітектура
вашого додатку диктує вибір протоколу.
Використовуйте правильний інструмент для
своєї задачі.
Створюйте ілюзію швидкості
Використовуйте SPA-архітектуру та
асинхронність, щоб інтерфейси відчувалися
миттєвими, навіть коли мережа повільна.
All Gemini Notebook
