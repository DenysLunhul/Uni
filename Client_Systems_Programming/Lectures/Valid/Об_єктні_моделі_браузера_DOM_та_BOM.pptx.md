# Об_єктні_моделі_браузера_DOM_та_BOM.pptx

OCR слайдів · 2026-10-10 · дослівний текст з картинок, можливі помилки розпізнавання

---

## Слайд 1

28
window. onload = init;
window,srjetne
L;
Обʼєктні моделі
браузера: DOM
та BOM
Програмування клієнтських
систем — Лекція 4 (Частина 1)
Lar
neeigotor.ucerigemt
salnobe. hono rwath
louae/on. hrof
htscory.toek0
window. onload = init; {
vindow.innerWidth).stot(bitar .id"b'f)!
nanch ()) {
m Gerini Notebook

## Слайд 2

Від статичного тексту до динамічного середовища
1. Сервер
HTTP/1.1 200 OK
Content-Type: text/html
<HTML>
< HEAD>
<TITLE>CERN Welcome</TITLE>
</HEAD>
<BODY>
<h1>CERN</h1>
<>The European Laboratory
for Particle Physics...</P>
</BODY>
</HTML>
2. Парсинг
3. Клієнт
Текст
BOM
Браузер отримує звичайний
рядок тексту (HTML) від
сервера через НТТР.
Браузер розбирає цей
текст і завантажує його в
оперативну пам'ять.
Текст перетворюється на
структуровані обʼєктні моделі
(DOM та BOM), якими може
керувати JavaScript.
mi Gemini Notebook

## Слайд 3

Архітектура керування: ВОМ проти DOM
BOM (Browser Object Model)
Кореневий обʼєкт: window (глобальний
контекст).
Область дії: Вікно браузера та його оточення.
Призначення: Взаємодія з браузером поза
межами веб-сторінки (історія, URL, екран,
геолокація).
Аналогія: Приладова панель автомобіля
(Dashboard).
DOM (Document Object Model)
Кореневий обʼєкт: document (дочірній елемент
window).
Область дії: Безпосередньо вміст веб-сторінки
(HTML).
Призначення: Читання, створення, зміна та
видалення структури, стилів і контенту
сторінки.
Аналогія: Креслення та двигун самого
автомобіля (Engine & Chassis).
m Gerini Notebook

## Слайд 4

BOM: Приладова панель браузера
window .location:
Робота з поточним URL.
window.history:
Управління історією cecii.
window
(Глобальний обʼєкт браузера)
window.navigator:
Інформація про браузер
та пристрій.
window. screen:
Характеристики дисплея
користувача.
window. document:
Міст до DOM (Document
Object Model).
Усі глобальні змінні та функції JavaScript у браузері автоматично стають властивостями обʼєкта window.
/ Gemini Notebook

## Слайд 5

ВОМ у дії: Основа для Single Page Applications (SPA)
location (Читання стану)
X
example.com/app?user=123
const params = new URLSearchParams (window. location. search);
const user = params. get ('user'); // ?user=123
123
history (Зміна стану без перезавантаження)
А Сторінка НЕ перезавантажується!
history. pushState({page: 2}, '''', "/page2");
history. replaceState({page: 2}, ''', "/updated");
Клік користувача
Зміна URL
(pushState)
m Gemini Notebook

## Слайд 6

ВОМ у дії: Зчитування середовища користувача
window.navigator (Хто цей користувач?)
window.screen (Який у нього дисплей?)
screen.width / screen.height
console. 1og(navigator.userAgent);
screen.availwidth / screen.availHeight
navigator. geolocation.getCurrentPosition...)
Дозволяє адаптувати логіку додатку до
фізичних розмірів екрану.
/m Gemini Notebook

## Слайд 7

DOM: Креслення веб-документа
X
document
<htm1>
<html>
<body>
<h1 class="title"›Привіт</h1>
</body>
</html>
<body>
<h1>
Привіт
DOM - це ієрархічне дерево обʼєктів. Кожен тег перетворюється на обʼєкт
(вузол/node), який має свої методи та властивості.
m Gemini Notebook

## Слайд 8

4 Головні типи вузлів DOM
Element (Вузол-Елемент)
<div id="app"></div>
Основні будівельні блоки сторінки (теги
HTML).
Text (Текстовий вузол)
<h1>Текст тут</h1>
Рядки тексту. Навіть пробіли та переноси
рядків у HTML-файлі створюють невидимі
текстові вузли!
Attribute (Вузол-Атрибут)
class="btn", href="url"
Характеристики елементів (зараз частіше
керуються через властивості елемента, а
не як окремі вузли).
Comment (Вузол-Коментар)
<! -- TODO: fix logic -->
Коментарі також є частиною DOM-дерева,
хоч і не відображаються на екрані.
mm Gemini Notebook

## Слайд 9

Пошук у DOM: Вибір цілі
Унікальний ідентифікатор (Найшвидший)
const app = document.getElementById('app');
CSS-селектор (Гнучкий, перший збіг)
const card = document. querySelector'. card.active');
Масовий вибір (Колекція)
const items = document. querySelectorAll('li');
Шукає один елемент за
атрибутом id. Повертає 1 обʼєкт.
Використовує синтаксис CSS.
Повертає перший знайдений
елемент.
Повертає NodeList (схожий на
масив) усіх елементів, що
відповідають селектору.
/m Gemini Notebook

## Слайд 10

Навігація по DOM: Переміщення деревом
previousElementSibling
parentNode
Поточний
Елемент
children
nextElementSibling
Розрізняйте childNodes (повертає всі типи вузлів, включаючи текст/пробіли)
та children (повертає тільки HTML-елементи).
/m Gemini Notebook

## Слайд 11

Створення та Вставка Елементів
Створення (Create)
Налаштування (Build)
const newDiv =
document. createElement(' div');
newDiv.className = 'alert';
Вставка (Insert)
document.body.append(newDiv);
Memory
append() (в кінець) vs prepend() (на початок).

## Слайд 12

Модифікація DOM: Зміна стану UI
element. textContent = "Нове Ім'я';
element. setAttribute(' src', 'new-img. jpg');
Безпечно змінює лише текст.
Змінює атрибути тегу.
User Profile Card
Lorem ipsum dolor sit amet,
consectetur adipiscing.
Follow
element. innerHTML = "<b>Жирний</b> текст;
Дозволяє парсинг HTML-тегів. Увага: ризик XSS!
element. classList. toggle(' active');
Динамічно додає або видаляє CSS-клас.
* Gemini Notebook

## Слайд 13

Синтез: Цикл Single Page Application (SPA)
1. Дія Користувача (User Action)
Клік по посиланню.
4. DOM (Оновлення UI)
Методи DOM динамічно
перебудовують лише
змінену частину екрану.
Результат: миттєва
реакція інтерфейсу без
перезавантаження
сторінки.
2. ВОМ (Управління станом)
history. pushState() оНОВЛЮЄ
URL без перезавантаження
сторінки.
3. Запит Даних (Fetch JSON)
JavaScript непомітно
запитує дані у сервера.
"пане": "Олена Пегренко",
address": "eyn. Beevenus, 18, Kule"
"nave": "Теан Коваленко",
address": "пр. Науки, 25, Харків"
/m Gemini Notebook

## Слайд 14

Шпаргалка: DOM та BOM
BOM Essentials
window (глобальний обʼєкт)
location. href (отримати/встановити URL)
location. search (параметри URL)
history .pushState() (зміна URL без
перезавантаження)
navigator. userAgent (дані браузера)
DOM Essentials
Пошук: querySelector(), querySelectorAl1(),
getElementById()
Створення: createElement (), append (),
prepend (), remove ()
Властивості: textContent, innerHTML
Класи: classList. add (), • remove (),
• toggle()
Атрибути: getAttribute(), setAttribute ()
Наступна лекція: Події (Events) - як реагувати на кліки та дії користувача!
m Gemini Notebook
