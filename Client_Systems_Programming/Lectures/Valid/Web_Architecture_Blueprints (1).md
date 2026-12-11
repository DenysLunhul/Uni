# Web_Architecture_Blueprints (1)

OCR слайдів · 2026-10-10 · дослівний текст з картинок, можливі помилки розпізнавання

---

## Слайд 1

Поглиблена
Веб-архітектура
Back-end, екосистема клієнтів та анатомія НІТР (Лекція 2)
Програмування клієнтських систем
'i Gemini Notebook

## Слайд 2

DATA FLOW IN
CLIENT-SERVER
INTERFACE
Хто формує
сучасний трафік?
an 18m8 00
0000
Web Browsers
HTML/JS Apps, SPAs
Server
Core
Mobile
(iOS/Android)
Native Apps, REST Consumers
230
Сучасна екосистема виходить за межі
браузерів. Від завантаження важких
SPA-додатків до тисяч мікро-запитів на
секунду від loT-сенсорів - усі вони
використовують єдиний універсальний
протокол зв'язку.
voiD по
GLOBAL
TRAFFIC
SOURCE
NETWORK
PROTOCOL
LAYER
108 802-AD CO
GRAN THATE BERE BAUTIES
IoT / Telemetry
High-frequency micro-requests
*i Gemini Notebook

## Слайд 3

GET /en-US/search?q=client+server HTTP/1.1
Host: developer.mozilla.org
User-Agent: Mozilla/5.0 (Windows NT 10.0)
Chrome/52.0
Cookie: sessionid=6ynxs23n52...
[Empty Body]
Дія та Маршрут (The Intent).
Вказує метод (GET - отримати,
POST - створити, PUT - оновити,
DELETE - знищити) та шлях
до ресурсу.
Службові відмітки (The Metadata).
Host (адреса будівлі),
User-Agent (хто стукає у двері),
Cookie (перепустка).
Посилка (The Payload).
У GET запитах порожнє,
у POST - містить дані.
*i Gemini Notebook

## Слайд 4

Передача даних: Як клієнт пакує «посилку»?
URL Parameters
?name=Ivan&age=20
Видимість: В адресному
рядку (Кешуються).
Використання: Фільтрація,
пошук, пагінація.
Небезпечно для секретів.
x-www-form-urlencoded
name=Ivan&age=20
(in Body)
Видимість: Приховані в тілі
запиту.
Використання: Класичні
HTML-форми. Обмежена
підтримка складних
структур.
JSON (JavaScript
Object Notation)
{"name": "Ivan"
"age": 20} (in Body)
Видимість: Приховані в
тілі запиту.
Використання: Сучасний
стандарт. Підтримує
вкладені обʼєкти та масиви.
Ідеально для REST API.
Mi Gemini Notebook

## Слайд 5

Памʼять у світі без памʼяті: Stateless HTTP, Сесії та Cookies.
НТТР не зберігає стан (Stateless). Кожен запит — це нова ізольована транзакція.
Для ідентифікації користувача між запитами клієнт змушений щоразу предʼявляти
цифрову «перепустку».
Service Desk
Service Desk
POST /login
(Credentials)
GET /profile
Cookie:
sessionid=123
TICKET
Set-Cookie:
sessionid=123
1. Сервер перевіряє дані та видає унікальний токен
(перепустку).
Profile Data
2. При наступних запитах клієнт зобовʼязаний
предʼявити токен, інакше сервер його не впізнає.
*i Gemini Notebook

## Слайд 6

Відповідь Сервера: Анатомія HTTP Response та Коди Стану
Raw HTTP Response
НТТР/1.1 200 ОК +
Date: Sat, 12 Oct 2024 14:30:00 GMT
Server: Apache/2.4.52 (Ubuntu)
Content-Type: text/html; charset=UTF-8 +
Content-Length: 1524
Connection: keep-alive
Вердикт (The Verdict). Код стану
та його текстове значення.
Метадані. Вказує клієнту, як саме
читати тіло (HTML, PDF, JSON).
<! DOCTYPE html>
<html>
<head>
<title>Welcome to our site</title›
</head>
<body>
<h1>Hello, world!</h1>
<p>This is a sample response from the server.</p>
</body>
</html>
Міні-довідник кодів стану
2xx
3xx
4xx
5xx
Успіх (Success)
Перенаправлення
(Redirection)
Помилка клієнта
(Client error - ти
помилився)
Помилка сервера
(Server error -я
помилився)
*i Gemini Notebook

## Слайд 7

Внутрішня будова
Back-end: Серверні рівні
Сервер — це не «чорний ящик»,
а чітко структурована фабрика.
Шарувата архітектура (MVC)
дозволяє відокремити бізнес-
логіку від маршрутизації та баз
даних для легкої підтримки.
Data Request
200
150
Presentation Tier (API / Views)
Приймає НТТР-запит, перевіряє
і параметри, повертає JSON або HTML
Маршрутизатор (Router).
Domain Logic Tier (Controllers)
«Мозок» додатку. Бізнес-логіка,
валідація, обчислення, алгоритми.
Persistence Tier (Models / DB)
Зберігання та отримання даних
(SQL/NoSQL).
700
Response
*i Gemini Notebook

## Слайд 8

Масштабування архітектури: Від моноліту до розподілених систем
Моноліт
Мікросервіси
Сервіс
Користувачів
API Call
Логіка
Єдина точка
ВІДМОВИ
HTTP/BON,
HTTP/JSON
Apl Call
API Call
Сервіс
Замовлень
Сервіс
Платежів
API OAll
HTTP/JSON
Event Bus
Сервіс
Продуктів
UI
База даних
Сервіс
Платежів
Уся логіка, UI та робота з БД злиті в єдину кодову базу.
Легко почати, але важко масштабувати. Збій одного
компонента може зупинити всю систему.
Ключові драйвери еволюції: Масштабованість (Scalability),
Підтримка (Maintainability) та Незалежність команд.
Мережа невеликих, сфокусованих серверів, що
спілкуються через HTTP/SON.
* Gemini Notebook

## Слайд 9

RESTful API: Дизайн інтерфейсів та гарантія сумісності
АРІ — це контракт. На відміну від веб-сайтів, мобільні додатки та ІоТ-прошивки
оновлюються повільно. Версіонування гарантує, що старі клієнти не зламаються
при зміні структури бази даних.
/v1/
/products
"id": 1,
"name": "Laptop"
https://api.example.com
/v2/
/products
"productId": "uuid-1",
"metadata": {
"name": "Laptop"
*i Gemini Notebook

## Слайд 10

Back-end у дії: Створення REST endpoint (Express.js)
const express = require(' express');
const app = express ();
app-get ('/api/v1/products', (req, res) => {+
const products = fetchFromDatabase() ;
res. status (200). json({ +
success: true,
data: products +
});
}) ;
1. Маршрутизація (Routing):
Звʼязуємо НТТР метод GET та
URL шлях.
2. НТТР Вердикт: Явно вказуємо
код 200 OK.
3. Корисне навантаження: Express
автоматично перетворює JS обʼєкт
у JSON та додає заголовок
Content-Type: application/json.
*i Gemini Notebook

## Слайд 11

Front-end у дії: Звернення до AP (Fetch API)
Клієнтський код формує намір, відправляє запит через мережу, чекає на відповідь
сервера та асинхронно розпаковує JSON для оновлення інтерфейсу без перезавантаження.
fetch('https://api.example.com/v1/products'
method: 'GET'
headers: { 'Accept': 'application/json' }
3)
• then (response =
if (! response.ok) throw new Error (
'HTTP Error: ${response.status}');
return response. json);
3)
. then(data => renderProducts(data.data)); +
1. Ініціація подорожі:
Формування базового НТТР-
запиту.
2. Очікування та перевірка:
Зчитування статус-коду та
парсинг тіла відповіді.
3. Використання даних:
Передача чистого JSON у
функцію рендеру інтерфейсу.
*i Gemini Notebook

## Слайд 12

Інструменти розробника: Зазираємо під капот
$ curl -x GET http://api.example.com/v1/products
-H 'Accept: application/json'
1
"status": 200,
"data": [
{
"id": 1,
"name": "Product A"
› G
~ C My API Calls
~ B
eET Products GET
> G
Products GET
My Products GET
GET
http://api.example.com/vl/products
Params Headers Body
Body
"success": true,
"data": [
{
"id": 1,
"name":
"Product A"
},
Sand
Fliter
Name
• index. html
• style.css
• products
Elements
Console
Network
Performance
Q I O Preserve log Disable cache | Notling
• Hide data URLs MI
Status
Type
Time
Waterfall
200
litml
3.B...
200
CSS
18.5...
200
prove...
3.1...
CURL
Рентген у терміналі.
Найшвидший спосіб відправити
сирий НТТР-запит
безпосередньо з командного
рядка.
Postman
Лабораторія АРІ. Візуальне
конструювання запитів,
збереження колекцій параметрів
та зручне тестування.
Network Monitor
Вбудований радар. Відстеження
всіх запитів, які робить браузер
під час завантаження сторінки
(Chrome/Firefox DevTools).
* Gemini Notebook

## Слайд 13

Повна картина: Життєвий цикл динамічного запиту
Універсальна мова НТТР обʼєднує розрізнені пристрої та бази даних у єдиний,
живий механізм. Від сенсора до бази даних і назад — за мілісекунди.
1. Клієнт: Формує
2. Мережа: HTTP POST
3. Маршрутизатор:
4. Логіка: Контролер
Fetch() запит.
(JSON payload).
Express.js розпізнає шлях.
валідує дані.
5. База Даних:
Збереження
(Persistence).
00
7. Завершення:
Дані успішно доставлені.
6. Відповідь:
Сервер генерує 200 OK (JSON).
'i Gemini Notebook
