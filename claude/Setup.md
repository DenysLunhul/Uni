# Середовище розробки

Налаштовано 2026-09-08 · macOS (Apple Silicon) · стосується всіх предметів

## Рантайми

Усе через Homebrew, кожен перевірений реальним запуском:

| Інструмент | Версія | Чим перевіряли |
|---|---|---|
| OpenJDK | 21.0.12.1 LTS | `javac -version` → `javac 21.0.12.1` |
| Scala | 3.9.0 (runner 1.16.0) | `scala -version` |
| Clojure CLI | 1.12.6 | `clojure -M -e "(println (+ 1 2 3))"` → `6` |
| sbt | 2.0.8 | зібрав і запустив тестовий Scala 3.3.4 проєкт → `12` |

Взято **21 LTS, а не 26** — Spark і Scala-тулінг зі свіжою JDK ще не дружать, а Spark є в програмі ФП.
JDK 26 стоїть поруч як залежність, але не використовується.

## Spark — ФП лаба 5

- Spark локально не встановлений: кластер піднімається в Docker (Docker Desktop, engine 29.7.2) з офіційного образу `apache/spark:4.2.1-scala2.13-java21-ubuntu` (≈ 1 ГБ, завантажено 2026-11-21) — `docker compose up -d` у `Functional_Programming/Labs/Lab_5/`, зупинити — `docker compose down`.
- Проєкт лаби — sbt 1.13.0 (`project/build.properties`, як у лабі 4) і **Scala 2.13.18**, а не 3: Spark 4.2.1 зібраний під Scala 2.13.18. `spark-sql` підключений як `Provided`, у jar іде лише код лаби.

## Python — теорія інформації

- `Information_Theory/.venv` — Python 3.14.7 (Homebrew `python@3.14`). Його створила IntelliJ для ноутбука лаби 1.
- Усередині: `ipykernel` (поставила IntelliJ), `scipy` 1.18.1 і `numpy` 2.5.3 (поставлено 2026-09-13 для звірки ентропії). `nbclient` 0.11.0 і `nbformat` 5.11.1 (поставлено 2026-10-31, щоб виконувати ноутбуки без IntelliJ). `graphviz` 0.21 (поставлено 2026-11-14 для дерев словника в лабі 5) — потребує програми Graphviz: `brew install graphviz` (16.1.1, команда `dot`). `scikit-learn` 1.9.1 (поставлено 2026-12-05 для звірки взаємної інформації в лабі 7).
- Пакети ставити так: `Information_Theory/.venv/bin/python -m pip install <пакет>`.
- Системний `/usr/bin/python3` — 3.9.6 без бібліотек, для лаб не використовується.

## Python — чисельні методи

- `Numerical_Analysis/.venv` — Python 3.12.14, створений uv 0.12.5 (`/opt/homebrew/bin/uv`, Python теж від uv) разом
  з проєктом IntelliJ, 2026-09-14. Опис проєкту — `Numerical_Analysis/pyproject.toml` і `uv.lock`, залежності: `numpy` і `matplotlib` (доданий 2026-11-14 для графіка в лабі 6).
- Пакети ставити так: `uv add <пакет>` у теці `Numerical_Analysis` — оновить `pyproject.toml` і `uv.lock`.
- Лаби запускаються з будь-якої теки: `Numerical_Analysis/.venv/bin/python Numerical_Analysis/Labs/Lab_1/Lab_1.py`.

## JAVA_HOME — чому це знадобилось

`openjdk@21` у Homebrew *keg-only*: встановлений, але навмисне не покладений у загальний `PATH`,
щоб не конфліктувати з іншими версіями Java. Тому `java` у терміналі не знаходився.

Штатний фікс, який радить Homebrew (`sudo ln -sfn ... /Library/Java/JavaVirtualMachines/`),
**не робили** — потребує пароля і змін у системній теці. Замість нього в `~/.zshrc` дописано:

```sh
export JAVA_HOME="/opt/homebrew/opt/openjdk@21/libexec/openjdk.jdk/Contents/Home"
export PATH="$JAVA_HOME/bin:$PATH"
```

- `PATH` — щоб **термінал** знаходив `java` / `javac`, коли їх набираєш
- `JAVA_HOME` — щоб **інструменти** (sbt, Metals, розширення VS Code) знали, *яку саме* JDK брати;
  вони не шукають у `PATH`, а читають цю змінну

Scala, Clojure і sbt — програми поверх тієї самої JVM, тому залежать від `JAVA_HOME`.

## IntelliJ IDEA — основна IDE

IntelliJ IDEA 2026.2.2, встановлена через JetBrains Toolbox (`~/Applications/IntelliJ IDEA.app`).
Стан на 2026-09-11:

- **Scala-плагін встановлений** (2026-09-11). Без нього IntelliJ не відкриє sbt-проєкт і не знає Scala.
  З ним працює перейменування з усіма використаннями — Shift+F6.
- **JDK в IntelliJ** (2026-09-11): `homebrew-21` (openjdk@21) і `26` (Homebrew `openjdk` 26.0.2.1).
  Проєкт лаби 2 імпортувався на `homebrew-21`; сама лаба перевірена на обох JDK.
  IntelliJ бере JDK зі своєї таблиці SDK, а не з `JAVA_HOME` у `~/.zshrc`.
- **Проєкти в IntelliJ**: `Functional_Programming` (лаба 1, звичайний проєкт IntelliJ) і окремо
  `Functional_Programming/Labs/Lab_2` (sbt-проєкт, імпорт пройшов 2026-09-11).
  sbt-лабу відкривати саме так — теку з `build.sbt`, окремим вікном. `.idea/` і `*.iml` — у `.gitignore`.

## VS Code

CLI `code` не в `PATH`. Викликати повним шляхом:

```sh
"/Applications/Visual Studio Code.app/Contents/Resources/app/bin/code" --list-extensions
```

### Мови курсу

| Розширення | ID | Для чого |
|---|---|---|
| Extension Pack for Java | `vscjava.vscode-java-pack` | LSP (Red Hat), дебагер, тести, Maven, Gradle |
| Metals | `scalameta.metals` | Scala LSP, worksheets, sbt/BSP |
| Scala Syntax | `scala-lang.scala` | підсвітка (підтягнулось з Metals) |
| Calva | `betterthantomorrow.calva` | Clojure: REPL, paredit, структурне редагування |

C# свідомо не ставили — у програмі курсу він альтернатива Java, не окрема тема.

### Markdown

| Розширення | ID | Для чого |
|---|---|---|
| Markdown All in One | `yzhang.markdown-all-in-one` | гарячі клавіші, TOC, таблиці, форматування |
| markdownlint | `davidanson.vscode-markdownlint` | лінт (MD013/MD033/MD041 вимкнені) |
| Markdown Preview Enhanced | `shd101wyy.markdown-preview-enhanced` | експорт у PDF/HTML, KaTeX, PlantUML |
| Mermaid preview | `bierner.markdown-mermaid` | діаграми в прев'ю |
| GitHub styles | `bierner.markdown-preview-github-styles` | прев'ю як на GitHub |
| Checkbox | `bierner.markdown-checkbox` | клікабельні чекбокси в прев'ю |
| Footnotes | `bierner.markdown-footnotes` | виноски в прев'ю |
| Table formatter | `fcrespo82.markdown-table-formatter` | вирівнювання таблиць |
| Markdown Paste Image | `telesoho.vscode-markdown-paste-image` | **Cmd+Alt+V** — вставка скріншота з буфера |

Скріншоти з лекцій лягають в `assets/` поруч із `.md` (`MarkdownPaste.path`).

### Загальні

Code Spell Checker + **український словник** (`cSpell.language: en,uk`), GitLens, EditorConfig,
Path Intellisense, Todo Tree, Material Icon Theme, YAML, Even Better TOML, Prettier, Rainbow CSV.

### Налаштування

`~/Library/Application Support/Code/User/settings.json` — створений з нуля, файлу не було.
Шлях до JDK 21 для `java.jdt.ls.java.home`, `java.configuration.runtimes`, `metals.javaHome`;
правопис `en,uk`; format-on-save **лише** для Markdown/JSON/YAML, не для Java/Scala.

## Граблі

- **sbt у теці без `build.sbt`** пише `failed to connect to server`. Це не поломка — так задумано.
- **sbt 2.0.8 з Homebrew запускає й проєкти на sbt 1.x** — версію бере з `project/build.properties`.
  У лабі 2 закріплено 1.13.0: sbt 1.x IntelliJ точно імпортує, щодо 2.x певності немає.
- sbt лишає фоновий сервер після запуску — зупиняється командою `sbt shutdown` у теці проєкту.
- **VS Code треба перезапустити** після встановлення розширень і правок `~/.zshrc`.
- `.editorconfig` у корені репозиторію: 4 пробіли для Java/Scala, 2 для решти.

## Що змінено поза репозиторієм

Якщо треба відкотити:

- `~/.zshrc` — 4 рядки під коментарем `# --- UNI / Функційне програмування ---`
- `~/Library/Application Support/Code/User/settings.json` — створений з нуля
- Homebrew: `openjdk@21`, `sbt`, `clojure`, `scala` (+ залежності)
- Запланована задача Claude «UNI: вечірній апдейт» (`uni-evening-update`, створено 2026-09-13) — щодня ~21:00
  нагадує внести апдейти. Файл — `~/.claude/scheduled-tasks/uni-evening-update/SKILL.md`, керувати — у бічній
  панелі Claude, розділ «Scheduled». Спрацьовує, лише коли застосунок відкритий.
