<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Game Scout — Инструкция по деплою</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500;700&family=Unbounded:wght@400;600;800&display=swap');

:root {
  --bg:      #0b0f1a;
  --panel:   #111827;
  --border:  #1e2d42;
  --accent:  #3b82f6;
  --green:   #22c55e;
  --yellow:  #f59e0b;
  --red:     #ef4444;
  --purple:  #a855f7;
  --text:    #e2e8f0;
  --muted:   #64748b;
  --code-bg: #0d1117;
}

* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }

body {
  background: var(--bg);
  color: var(--text);
  font-family: 'JetBrains Mono', monospace;
  line-height: 1.7;
  min-height: 100vh;
}

/* ── Grid background ── */
body::before {
  content: '';
  position: fixed; inset: 0;
  background-image:
    linear-gradient(rgba(59,130,246,.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(59,130,246,.03) 1px, transparent 1px);
  background-size: 40px 40px;
  pointer-events: none;
  z-index: 0;
}

.container {
  max-width: 860px;
  margin: 0 auto;
  padding: 48px 24px 80px;
  position: relative; z-index: 1;
}

/* ── Header ── */
.hero {
  text-align: center;
  padding: 60px 0 48px;
}
.hero-icon {
  font-size: 64px;
  display: block;
  margin-bottom: 20px;
  animation: float 3s ease-in-out infinite;
}
@keyframes float {
  0%,100% { transform: translateY(0); }
  50%      { transform: translateY(-10px); }
}
.hero h1 {
  font-family: 'Unbounded', sans-serif;
  font-size: clamp(28px, 5vw, 48px);
  font-weight: 800;
  background: linear-gradient(135deg, #60a5fa 0%, #a855f7 50%, #22c55e 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  margin-bottom: 12px;
}
.hero-sub {
  color: var(--muted);
  font-size: 14px;
}

/* ── Navigation ── */
.nav {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
  justify-content: center;
  margin-bottom: 48px;
}
.nav a {
  padding: 6px 16px;
  border: 1px solid var(--border);
  border-radius: 20px;
  color: var(--muted);
  text-decoration: none;
  font-size: 12px;
  transition: all .2s;
}
.nav a:hover { border-color: var(--accent); color: var(--accent); }

/* ── Section ── */
section {
  margin-bottom: 48px;
}
.section-label {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 20px;
}
.step-num {
  width: 32px; height: 32px;
  border-radius: 8px;
  background: linear-gradient(135deg, var(--accent), var(--purple));
  display: flex; align-items: center; justify-content: center;
  font-family: 'Unbounded', sans-serif;
  font-size: 13px; font-weight: 800;
  flex-shrink: 0;
}
h2 {
  font-family: 'Unbounded', sans-serif;
  font-size: 18px;
  font-weight: 600;
  color: var(--text);
}
h3 {
  font-family: 'Unbounded', sans-serif;
  font-size: 14px;
  font-weight: 600;
  color: var(--text);
  margin-bottom: 12px;
}

/* ── Card ── */
.card {
  background: var(--panel);
  border: 1px solid var(--border);
  border-radius: 14px;
  padding: 24px;
  margin-bottom: 16px;
}
.card-platform {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 16px;
}
.platform-badge {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 11px;
  font-weight: 700;
  font-family: 'Unbounded', sans-serif;
}
.badge-railway { background: #7c3aed22; color: #a855f7; border: 1px solid #7c3aed44; }
.badge-render  { background: #0ea5e922; color: #38bdf8; border: 1px solid #0ea5e944; }
.badge-free    { background: #22c55e22; color: #4ade80; border: 1px solid #22c55e44; }
.badge-warn    { background: #f59e0b22; color: #fbbf24; border: 1px solid #f59e0b44; }

/* ── Code block ── */
.code-block {
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-radius: 10px;
  overflow: hidden;
  margin: 12px 0;
}
.code-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 14px;
  border-bottom: 1px solid var(--border);
  background: #0d1117;
}
.code-lang {
  font-size: 11px;
  color: var(--muted);
}
.copy-btn {
  font-size: 11px;
  color: var(--muted);
  background: none;
  border: 1px solid var(--border);
  border-radius: 4px;
  padding: 2px 8px;
  cursor: pointer;
  font-family: 'JetBrains Mono', monospace;
  transition: all .2s;
}
.copy-btn:hover { color: var(--accent); border-color: var(--accent); }
pre {
  padding: 16px;
  overflow-x: auto;
  font-size: 13px;
  line-height: 1.6;
}
code { font-family: 'JetBrains Mono', monospace; }
.kw  { color: #ff7b72; }
.str { color: #a5d6ff; }
.cm  { color: #6e7681; font-style: italic; }
.fn  { color: #d2a8ff; }
.var { color: #ffa657; }

/* ── Steps list ── */
.steps {
  counter-reset: steps;
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 12px;
}
.steps li {
  display: flex;
  gap: 14px;
  padding: 16px;
  background: var(--panel);
  border: 1px solid var(--border);
  border-radius: 10px;
  counter-increment: steps;
  position: relative;
  transition: border-color .2s;
}
.steps li:hover { border-color: var(--accent); }
.steps li::before {
  content: counter(steps);
  width: 26px; height: 26px;
  background: var(--border);
  border-radius: 6px;
  display: flex; align-items: center; justify-content: center;
  font-size: 12px; font-weight: 700;
  color: var(--accent);
  flex-shrink: 0;
}
.step-text { font-size: 13px; line-height: 1.6; }
.step-text strong { color: var(--accent); }
.step-text code {
  background: var(--code-bg);
  padding: 1px 6px;
  border-radius: 4px;
  font-size: 12px;
  color: #ffa657;
}

/* ── Env table ── */
.env-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}
.env-table th {
  text-align: left;
  padding: 10px 14px;
  border-bottom: 1px solid var(--border);
  color: var(--muted);
  font-weight: 500;
  font-size: 11px;
}
.env-table td {
  padding: 10px 14px;
  border-bottom: 1px solid #1a2030;
  vertical-align: top;
}
.env-table tr:last-child td { border-bottom: none; }
.env-key {
  color: #ffa657;
  white-space: nowrap;
}
.env-req { color: var(--red); font-size: 11px; }
.env-opt { color: var(--green); font-size: 11px; }

/* ── Alert ── */
.alert {
  display: flex;
  gap: 12px;
  padding: 14px 16px;
  border-radius: 10px;
  font-size: 13px;
  margin: 16px 0;
  line-height: 1.6;
}
.alert-warn { background: #f59e0b11; border: 1px solid #f59e0b33; }
.alert-info { background: #3b82f611; border: 1px solid #3b82f633; }
.alert-success { background: #22c55e11; border: 1px solid #22c55e33; }
.alert-icon { font-size: 18px; flex-shrink: 0; }

/* ── File tree ── */
.file-tree {
  background: var(--code-bg);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 16px 20px;
  font-size: 13px;
  line-height: 2;
}
.file-tree .dir  { color: #60a5fa; }
.file-tree .file { color: var(--text); }
.file-tree .note { color: var(--muted); font-size: 11px; }

/* ── Divider ── */
.divider {
  border: none;
  border-top: 1px solid var(--border);
  margin: 40px 0;
}

/* ── Comparison table ── */
.compare {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}
.compare th {
  padding: 12px 16px;
  background: var(--code-bg);
  font-family: 'Unbounded', sans-serif;
  font-size: 12px;
  font-weight: 600;
  text-align: left;
}
.compare th:first-child { border-radius: 10px 0 0 0; }
.compare th:last-child  { border-radius: 0 10px 0 0; }
.compare td {
  padding: 12px 16px;
  border-top: 1px solid var(--border);
}
.compare tr:last-child td:first-child { border-radius: 0 0 0 10px; }
.compare tr:last-child td:last-child  { border-radius: 0 0 10px 0; }
.yes { color: var(--green); }
.no  { color: var(--red); }
.mid { color: var(--yellow); }

/* ── Responsive ── */
@media (max-width: 600px) {
  .container { padding: 24px 16px 60px; }
  .hero { padding: 40px 0 32px; }
  .card { padding: 16px; }
}
</style>
</head>
<body>
<div class="container">

  <!-- Hero -->
  <div class="hero">
    <span class="hero-icon">🎮</span>
    <h1>Game Scout Bot</h1>
    <p class="hero-sub">Инструкция по деплою на Railway и Render</p>
  </div>

  <!-- Nav -->
  <nav class="nav">
    <a href="#structure">Структура</a>
    <a href="#botfather">BotFather</a>
    <a href="#github">GitHub</a>
    <a href="#railway">Railway</a>
    <a href="#render">Render</a>
    <a href="#env">Переменные</a>
    <a href="#local">Локально</a>
    <a href="#compare">Сравнение</a>
  </nav>

  <!-- 0. Сравнение платформ -->
  <section id="compare">
    <div class="section-label">
      <span style="font-size:22px">⚖️</span>
      <h2>Railway vs Render — что выбрать?</h2>
    </div>
    <div class="card" style="padding:0;overflow:hidden">
      <table class="compare">
        <thead>
          <tr>
            <th>Параметр</th>
            <th style="color:#a855f7">🟣 Railway</th>
            <th style="color:#38bdf8">🔵 Render</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td>Бесплатный план</td>
            <td class="yes">✓ $5 кредитов/месяц</td>
            <td class="yes">✓ 750 часов/месяц</td>
          </tr>
          <tr>
            <td>Sleep при простое</td>
            <td class="yes">✗ Не засыпает</td>
            <td class="no">✓ Засыпает (15 мин)</td>
          </tr>
          <tr>
            <td>Сложность настройки</td>
            <td class="yes">⚡ Очень просто</td>
            <td class="mid">🔧 Немного сложнее</td>
          </tr>
          <tr>
            <td>Автодеплой из GitHub</td>
            <td class="yes">✓ Да</td>
            <td class="yes">✓ Да</td>
          </tr>
          <tr>
            <td>Логи в реальном времени</td>
            <td class="yes">✓ Да</td>
            <td class="yes">✓ Да</td>
          </tr>
          <tr>
            <td>Рекомендую для бота</td>
            <td class="yes">⭐ Лучший выбор</td>
            <td class="mid">🆗 Подходит</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="alert alert-info">
      <span class="alert-icon">💡</span>
      <span><strong>Совет:</strong> Для Telegram-бота Railway предпочтительнее — сервис не засыпает, бот всегда онлайн. На Render бесплатный план засыпает через 15 минут бездействия, и первый запрос после пробуждения может занять ~30 секунд.</span>
    </div>
  </section>

  <hr class="divider"/>

  <!-- 1. Структура файлов -->
  <section id="structure">
    <div class="section-label">
      <div class="step-num">📁</div>
      <h2>Структура проекта</h2>
    </div>
    <div class="file-tree">
      <div><span class="dir">game_scout/</span></div>
      <div>&nbsp;&nbsp;├── <span class="file">bot.py</span> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="note">← основной файл бота</span></div>
      <div>&nbsp;&nbsp;├── <span class="file">requirements.txt</span> &nbsp;<span class="note">← зависимости Python</span></div>
      <div>&nbsp;&nbsp;├── <span class="file">Procfile</span> &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<span class="note">← команда запуска</span></div>
      <div>&nbsp;&nbsp;├── <span class="file">railway.toml</span> &nbsp;&nbsp;&nbsp;<span class="note">← конфиг для Railway</span></div>
      <div>&nbsp;&nbsp;├── <span class="file">render.yaml</span> &nbsp;&nbsp;&nbsp;&nbsp;<span class="note">← конфиг для Render</span></div>
      <div>&nbsp;&nbsp;├── <span class="file">.env.example</span> &nbsp;&nbsp;&nbsp;<span class="note">← пример переменных</span></div>
      <div>&nbsp;&nbsp;└── <span class="file">.gitignore</span> &nbsp;&nbsp;&nbsp;&nbsp;<span class="note">← исключает .env из git</span></div>
    </div>
  </section>

  <!-- 2. BotFather -->
  <section id="botfather">
    <div class="section-label">
      <div class="step-num">1</div>
      <h2>Создание бота в Telegram</h2>
    </div>
    <div class="card">
      <ul class="steps">
        <li><div class="step-text">Откройте Telegram и найдите <strong>@BotFather</strong></div></li>
        <li><div class="step-text">Отправьте команду <code>/newbot</code></div></li>
        <li><div class="step-text">Введите <strong>имя бота</strong> (например: <code>Game Scout</code>)</div></li>
        <li><div class="step-text">Введите <strong>username</strong> (должен заканчиваться на <code>bot</code>, например: <code>gamescout_mybot</code>)</div></li>
        <li><div class="step-text">BotFather выдаст токен вида <code>1234567890:ABCdef...</code> — <strong>скопируйте его</strong>, он понадобится позже</div></li>
      </ul>
      <div class="alert alert-warn" style="margin-top:16px">
        <span class="alert-icon">⚠️</span>
        <span>Никогда не публикуйте токен в открытых репозиториях! Файл <code>.env</code> уже добавлен в <code>.gitignore</code>.</span>
      </div>
    </div>
  </section>

  <!-- 3. GitHub -->
  <section id="github">
    <div class="section-label">
      <div class="step-num">2</div>
      <h2>Загрузка кода на GitHub</h2>
    </div>
    <div class="card">
      <h3>Создайте репозиторий и загрузите файлы:</h3>
      <ul class="steps">
        <li><div class="step-text">Зарегистрируйтесь на <strong>github.com</strong> (если ещё нет аккаунта)</div></li>
        <li><div class="step-text">Нажмите <strong>New repository</strong>, введите имя <code>game-scout-bot</code>, выберите <strong>Private</strong>, нажмите Create</div></li>
        <li><div class="step-text">Установите Git на компьютер: <strong>git-scm.com/downloads</strong></div></li>
      </ul>

      <div class="code-block" style="margin-top:16px">
        <div class="code-header">
          <span class="code-lang">bash — Terminal / PowerShell</span>
          <button class="copy-btn" onclick="copyCode(this)">copy</button>
        </div>
        <pre><code><span class="cm"># Войдите в папку с файлами бота</span>
cd game_scout

<span class="cm"># Инициализируйте git-репозиторий</span>
git init
git add .
git commit -m "Initial commit: Game Scout bot"

<span class="cm"># Подключите ваш репозиторий (замените USERNAME и REPO)</span>
git remote add origin https://github.com/USERNAME/game-scout-bot.git

<span class="cm"># Загрузите код</span>
git push -u origin main</code></pre>
      </div>
    </div>
  </section>

  <hr class="divider"/>

  <!-- 4. Railway -->
  <section id="railway">
    <div class="section-label">
      <div class="step-num">3</div>
      <h2>Деплой на Railway</h2>
    </div>

    <div class="card">
      <div class="card-platform">
        <span style="font-size:24px">🟣</span>
        <span class="platform-badge badge-railway">RAILWAY</span>
        <span class="platform-badge badge-free">БЕСПЛАТНО</span>
      </div>

      <ul class="steps">
        <li><div class="step-text">Перейдите на <strong>railway.app</strong> и нажмите <strong>Login</strong> → войдите через GitHub</div></li>
        <li><div class="step-text">Нажмите <strong>New Project</strong> → <strong>Deploy from GitHub repo</strong></div></li>
        <li><div class="step-text">Выберите репозиторий <code>game-scout-bot</code> и нажмите <strong>Deploy Now</strong></div></li>
        <li><div class="step-text">Railway автоматически определит Python и установит зависимости из <code>requirements.txt</code></div></li>
        <li><div class="step-text">Перейдите во вкладку <strong>Variables</strong> и добавьте переменные окружения (см. раздел ниже)</div></li>
        <li><div class="step-text">Перейдите во вкладку <strong>Settings</strong> → <strong>Networking</strong> → нажмите <strong>Generate Domain</strong>. Скопируйте URL вида <code>https://game-scout-xxx.up.railway.app</code></div></li>
        <li><div class="step-text">Вернитесь во вкладку <strong>Variables</strong> и добавьте <code>WEBHOOK_HOST</code> с полученным URL</div></li>
        <li><div class="step-text">Railway автоматически перезапустит сервис. Проверьте логи во вкладке <strong>Deployments</strong></div></li>
      </ul>

      <div class="alert alert-success" style="margin-top:16px">
        <span class="alert-icon">✅</span>
        <span>В логах должна появиться строка: <code>Webhook set → https://your-url.up.railway.app/webhook</code></span>
      </div>
    </div>
  </section>

  <!-- 5. Render -->
  <section id="render">
    <div class="section-label">
      <div class="step-num">4</div>
      <h2>Деплой на Render</h2>
    </div>

    <div class="card">
      <div class="card-platform">
        <span style="font-size:24px">🔵</span>
        <span class="platform-badge badge-render">RENDER</span>
        <span class="platform-badge badge-free">БЕСПЛАТНО</span>
        <span class="platform-badge badge-warn">ЗАСЫПАЕТ</span>
      </div>

      <ul class="steps">
        <li><div class="step-text">Перейдите на <strong>render.com</strong> → <strong>Sign Up</strong> через GitHub</div></li>
        <li><div class="step-text">Нажмите <strong>New +</strong> → <strong>Web Service</strong></div></li>
        <li><div class="step-text">Выберите репозиторий <code>game-scout-bot</code> и нажмите <strong>Connect</strong></div></li>
        <li><div class="step-text">Заполните поля: <br/>
          &bull; Name: <code>game-scout-bot</code><br/>
          &bull; Runtime: <code>Python 3</code><br/>
          &bull; Build Command: <code>pip install -r requirements.txt</code><br/>
          &bull; Start Command: <code>python bot.py</code>
        </div></li>
        <li><div class="step-text">В разделе <strong>Environment Variables</strong> добавьте переменные (см. ниже). <code>WEBHOOK_HOST</code> пока пропустите</div></li>
        <li><div class="step-text">Нажмите <strong>Create Web Service</strong>. Дождитесь деплоя (~2–3 минуты)</div></li>
        <li><div class="step-text">После деплоя Render покажет URL вида <code>https://game-scout-bot.onrender.com</code> — скопируйте его</div></li>
        <li><div class="step-text">Вернитесь в <strong>Environment</strong> и добавьте <code>WEBHOOK_HOST</code> с этим URL, затем нажмите <strong>Save Changes</strong> (сервис перезапустится)</div></li>
      </ul>

      <div class="alert alert-warn" style="margin-top:16px">
        <span class="alert-icon">⚠️</span>
        <span>На бесплатном плане Render сервис засыпает через 15 мин простоя. Чтобы этого избежать — используйте платный план ($7/мес) или перейдите на Railway.</span>
      </div>
    </div>
  </section>

  <!-- 6. ENV Variables -->
  <section id="env">
    <div class="section-label">
      <div class="step-num">5</div>
      <h2>Переменные окружения</h2>
    </div>

    <div class="card" style="padding:0;overflow:hidden">
      <table class="env-table">
        <thead>
          <tr>
            <th>Переменная</th>
            <th>Значение</th>
            <th>Обязательно</th>
            <th>Описание</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td class="env-key">BOT_TOKEN</td>
            <td><code>1234...ABCD</code></td>
            <td class="env-req">✗ ДА</td>
            <td>Токен от @BotFather</td>
          </tr>
          <tr>
            <td class="env-key">WEBHOOK_HOST</td>
            <td><code>https://your.app</code></td>
            <td class="env-req">✗ ДА</td>
            <td>Публичный URL сервиса (без / в конце)</td>
          </tr>
          <tr>
            <td class="env-key">WEBHOOK_PATH</td>
            <td><code>/webhook</code></td>
            <td class="env-opt">✓ нет</td>
            <td>Путь для вебхука (по умолчанию <code>/webhook</code>)</td>
          </tr>
          <tr>
            <td class="env-key">WEBHOOK_SECRET</td>
            <td><code>random_string</code></td>
            <td class="env-opt">✓ нет</td>
            <td>Секрет для защиты вебхука</td>
          </tr>
          <tr>
            <td class="env-key">PORT</td>
            <td><code>8080</code></td>
            <td class="env-opt">✓ нет</td>
            <td>Задаётся платформой автоматически</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="alert alert-info" style="margin-top:0">
      <span class="alert-icon">ℹ️</span>
      <span>Переменная <code>PORT</code> устанавливается платформой автоматически — не задавайте её вручную. Railway и Render сами передают нужный порт.</span>
    </div>
  </section>

  <!-- 7. Локальный запуск -->
  <section id="local">
    <div class="section-label">
      <div class="step-num">6</div>
      <h2>Локальный запуск для тестирования</h2>
    </div>

    <div class="card">
      <h3>Без WEBHOOK_HOST бот запускается в режиме polling:</h3>
      <div class="code-block">
        <div class="code-header">
          <span class="code-lang">bash</span>
          <button class="copy-btn" onclick="copyCode(this)">copy</button>
        </div>
        <pre><code><span class="cm"># 1. Установите зависимости</span>
pip install -r requirements.txt

<span class="cm"># 2. Создайте .env из шаблона</span>
cp .env.example .env

<span class="cm"># 3. Откройте .env и вставьте BOT_TOKEN</span>
<span class="cm">#    WEBHOOK_HOST оставьте пустым!</span>

<span class="cm"># 4. Запустите</span>
python bot.py</code></pre>
      </div>

      <div class="alert alert-success">
        <span class="alert-icon">✅</span>
        <span>В терминале должно появиться: <code>Running in POLLING mode</code></span>
      </div>
    </div>
  </section>

  <!-- 8. Проверка -->
  <section>
    <div class="section-label">
      <div class="step-num">7</div>
      <h2>Проверка после деплоя</h2>
    </div>
    <div class="card">
      <ul class="steps">
        <li><div class="step-text">Откройте ваш бот в Telegram (по username, который задали в BotFather)</div></li>
        <li><div class="step-text">Отправьте команду <code>/start</code> — должно появиться приветственное сообщение с кнопками</div></li>
        <li><div class="step-text">Нажмите <strong>🎁 Раздачи игр</strong> → выберите платформу → убедитесь что список загружается</div></li>
        <li><div class="step-text">Нажмите <strong>📉 Мониторинг скидок</strong> → введите название игры (например <code>GTA V</code>)</div></li>
        <li><div class="step-text">Проверьте <strong>логи</strong> на платформе — там не должно быть ошибок</div></li>
      </ul>

      <div class="alert alert-warn" style="margin-top:16px">
        <span class="alert-icon">🔧</span>
        <span>Если бот не отвечает — убедитесь что <code>WEBHOOK_HOST</code> указан без слеша в конце и совпадает с реальным URL сервиса. Проверьте логи платформы.</span>
      </div>
    </div>
  </section>

  <!-- Footer -->
  <div style="text-align:center; margin-top:60px; color:var(--muted); font-size:12px; line-height:2">
    <div style="font-size:28px;margin-bottom:8px">🎮</div>
    <div>Game Scout Bot — Инструкция по деплою</div>
    <div>Railway &bull; Render &bull; aiogram 3 &bull; Python 3.11+</div>
  </div>

</div>

<script>
function copyCode(btn) {
  const pre = btn.closest('.code-block').querySelector('pre');
  const text = pre.textContent;
  navigator.clipboard.writeText(text).then(() => {
    btn.textContent = 'copied!';
    btn.style.color = '#22c55e';
    btn.style.borderColor = '#22c55e';
    setTimeout(() => {
      btn.textContent = 'copy';
      btn.style.color = '';
      btn.style.borderColor = '';
    }, 2000);
  });
}
</script>
</body>
</html>
