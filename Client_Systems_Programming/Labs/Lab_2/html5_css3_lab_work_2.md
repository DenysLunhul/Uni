# ПКС — лабораторна робота 2 — HTML5 і CSS3 — сирий текст

Автоматично витягнуто з `html5_css3_lab_work_2.pdf` · 2026-12-05

> Це **дослівний текст** для швидкого пошуку — не конспект. Формули можуть бути спотворені,
> за точним записом — у сам PDF.

---

## Сторінка 1

ЛАБОРАТОРНА РОБОТА №2: HTML5 СЕМАНТИКА, ВЕБ-ФОРМИ ТА
CSS3 LAYOUTS
Практикум з верстки адаптивної сторінки та інтерактивної форми за допомогою Flexbox, Grid та Media Queries
Курс: Програмування клієнтських систем Тривалість: 2 академічні години
Тема: HTML5, CSS3, Flexbox, Grid, RWD Рівень: Базовий / Середній
1. Мета роботи та необхідне обладнання
Мета: Отримати практичні навички створення семантичної розмітки документа HTML5, побудови інтерактивних веб-форм із
клієнтською валідацією, а також проектування адаптивних веб-інтерфейсів за допомогою сучасних методів CSS3 (Flexbox, CSS Grid
та Media Queries).
Обладнання та ПЗ: Персональний комп'ютер, веб-браузер (Google Chrome або Mozilla Firefox), текстовий редактор коду (Visual
Studio Code рекомендується).
2. Завдання 1: Побудова семантичного HTML5 каркаса
1.1. Створіть робочу директорію проєкту та файл index.html.
1.2. Розмістіть базову структуру HTML5-документа, додавши обов'язковий мета-тег viewport для адаптивності:
<!DOCTYPE html>
<html lang="uk">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Лабораторна робота №2</title>
<link rel="stylesheet" href="styles.css">
</head>
<body>
<header><h1>Портал Клієнтських Систем</h1></header>
<nav>
<a href="#">Головна</a>
<a href="#">Форма</a>
<a href="#">Контакти</a>
</nav>
<div class="container">
<main id="content"><!-- Контент і форма сюди --></main>
<aside><h3>Корисні посилання</h3><p>Документація MDN Web Docs</p></aside>
</div>
<footer><p>&copy; 2026 Університетський курс</p></footer>
</body>
</html>
3. Завдання 2: Створення інтерактивної веб-форми з валідацією
2.1. Всередині елемента <main> створіть форму реєстрації студента <form action="#" method="POST">.
2.2. Додайте поля введення із застосуванням клієнтської валідації HTML5 (required, min, max):
Курс 'Програмування клієнтських систем' | Лабораторна робота №2 Стор. 1

## Сторінка 2

<form action="#" method="POST" class="registration-form">
<h2>Реєстрація на курс</h2>
<label for="fullname">Повне ім'я:</label>
<input type="text" id="fullname" name="fullname" required placeholder="Іван Іванов">
<label for="email">Електронна пошта:</label>
<input type="email" id="email" name="email" required placeholder="student@univ.edu.ua">
<label for="course">Курс навчання:</label>
<input type="number" id="course" name="course" min="1" max="6" value="3">
<label for="specialty">Спеціальність:</label>
<select id="specialty" name="specialty">
<option value="se">Інженерія програмного забезпечення</option>
<option value="cs">Комп'ютерні науки</option>
</select>
<button type="submit" class="btn-submit">Зареєструватися</button>
</form>
Курс 'Програмування клієнтських систем' | Лабораторна робота №2 Стор. 2

## Сторінка 3

4. Завдання 3: Стилізація та макетування за допомогою CSS3 (Flexbox & Grid)
3.1. Створіть файл styles.css та зафіксуйте універсальний скидач box-sizing: border-box.
3.2. Налаштуйте навігаційну панель <nav> за допомогою **Flexbox**, а макет .container за допомогою **CSS Grid**:
/* 1. Глобальне скидання та Box Model */
* {
box-sizing: border-box;
margin: 0;
padding: 0;
}
body {
font-family: 'Segoe UI', Tahoma, sans-serif;
line-height: 1.6;
color: #333;
background-color: #f4f6f9;
}
/* 2. Навігація на Flexbox */
nav {
display: flex;
justify-content: center;
gap: 20px;
background-color: #1e293b;
padding: 12px;
}
nav a {
color: #fff;
text-decoration: none;
font-weight: bold;
}
/* 3. Адаптивний макет на CSS Grid */
.container {
display: grid;
grid-template-columns: 1fr; /* 1 колонка на мобільних */
gap: 20px;
max-width: 1100px;
margin: 20px auto;
padding: 0 15px;
}
5. Завдання 4: Mobile-First Адаптивність (Media Queries)
4.1. Додайте медіа-запит для планшетів та десктопів (ширина екрана від 768px), перевівши макет сторінки у двоколонковий сітковий
макет:
/* Адаптація для десктопів та планшетів */
@media (min-width: 768px) {
.container {
grid-template-columns: 3fr 1fr; /* Main займає 3/4, Aside 1/4 */
}
.registration-form {
background: #fff;
padding: 25px;
border-radius: 8px;
box-shadow: 0 4px 6px rgba(0,0,0,0.1);
}
}
6. Контрольні запитання для захисту роботи
• У чому полягає відмінність між семантичними тегами <article> та <section>?
• Чому правило * { box-sizing: border-box; } є стандартом для сучасних веб-розробників?
• Яка відмінність між HTTP-методами відправки форм GET та POST з точки зору передачі даних?
• У яких випадках слід використовувати Flexbox (1D), а коли краще застосувати CSS Grid (2D)?
Курс 'Програмування клієнтських систем' | Лабораторна робота №2 Стор. 3

## Сторінка 4

• Яку роль відіграє мета-тег viewport у створенні Mobile-First адаптивних інтерфейсів?
7. Вимоги до звіту
Звіт має містити: титульну сторінку, тему та мету роботи, вихідний код файлів index.html та styles.css, скріншоти відображення
сторінки у браузері на мобільному та десктопному дозволах, а також письмові відповіді на контрольні запитання.
Курс 'Програмування клієнтських систем' | Лабораторна робота №2 Стор. 4
