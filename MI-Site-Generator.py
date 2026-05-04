# generate_page.py

html = """<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>ООО Мединдекс</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <main class="page">
        <section class="card">
            <h1>ООО «Мединдекс»</h1>

            <p>
                ООО «Мединдекс» — компания-разработчик программного обеспечения,
                специализирующаяся на ИТ-решениях для медицинской сферы.
            </p>

            <h2>Основные направления деятельности</h2>
            <ul>
                <li>Автоматизация бизнес-процессов</li>
                <li>Заказная разработка программного обеспечения</li>
                <li>Разработка экспертных систем</li>
                <li>ИТ-консалтинг</li>
                <li>Инженерные разработки</li>
                <li>Техническая поддержка</li>
            </ul>

            <h2>Информационные и ИТ-активы</h2>
            <table>
                <tr>
                    <th>Категория</th>
                    <th>Актив</th>
                    <th>Ценность</th>
                </tr>
                <tr>
                    <td>Информационные активы</td>
                    <td>Данные клиентов, медицинские данные, данные заказов</td>
                    <td>Критичная</td>
                </tr>
                <tr>
                    <td>Программное обеспечение</td>
                    <td>Backend-сервисы, API, web-приложения, микросервисы</td>
                    <td>Критичная</td>
                </tr>
                <tr>
                    <td>Инфраструктура</td>
                    <td>GitLab, Jira, Confluence, Docker, PostgreSQL, MongoDB, RabbitMQ</td>
                    <td>Высокая</td>
                </tr>
            </table>

            <h2>Используемые технологии</h2>
            <p>
                C#, .NET Core, Docker, PostgreSQL, MongoDB, RabbitMQ,
                WebAPI, MVC, WCF, Angular, React, Jira, Confluence,
                GitLab, TeamCity.
            </p>
        </section>
    </main>
</body>
</html>
"""

css = """
body {
    margin: 0;
    font-family: Rubik, sans-serif;
    background: #f4f7fb;
    color: #1f2933;
}

.page {
    max-width: 1000px;
    margin: 40px auto;
    padding: 20px;
}

.card {
    background: #ffffff;
    border-radius: 16px;
    padding: 32px;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
}

h1 {
    color: #0b3d91;
    font-size: 36px;
    margin-bottom: 16px;
}

h2 {
    color: #174ea6;
    margin-top: 28px;
}

p, li {
    font-size: 18px;
    line-height: 1.6;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 16px;
}

th, td {
    border: 1px solid #d0d7de;
    padding: 12px;
    text-align: left;
}

th {
    background: #e8f0fe;
}
"""

with open("index.html", "w", encoding="utf-8") as file:
    file.write(html)

with open("style.css", "w", encoding="utf-8") as file:
    file.write(css)

print("Файлы index.html и style.css успешно созданы.")