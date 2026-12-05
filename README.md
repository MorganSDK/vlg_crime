# VLG CRIME — портал и Android

1. Создайте публичный репозиторий GitHub с именем `vlg-news`, ветка main.
2. Загрузите все файлы из архива в корень репозитория, включая скрытую папку `.github`. Удобнее через GitHub Desktop или Git CLI (см. команды ниже).
3. Settings → Pages → Build and deployment → Source → GitHub Actions.
4. Settings → Actions → General → Workflow permissions: разрешите Read and write permissions, если доступно.
5. Actions → Publish news website → Run workflow → main. Дождитесь зелёного статуса. Адрес: https://ВАШ-ЛОГИН.github.io/vlg-news/.
6. Actions → Build Android APK → Run workflow → main. Откройте завершённый запуск, скачайте VLG-CRIME-APK из Artifacts, распакуйте app-debug.apk.
7. Перенесите APK на Android, разрешите установку из выбранного источника и установите. Для публичного релиза настройте постоянный ключ подписи; debug APK только для тестов.

## Git CLI (в папке распакованного проекта)
```
git init -b main
git add .
git commit -m "Launch VLG CRIME"
git remote add origin https://github.com/ВАШ-ЛОГИН/vlg-news.git
git push -u origin main
```
Создавайте пустой репозиторий без README. Если Git требует имя/email, настройте git config user.name и git config user.email. Для авторизации используйте GitHub Desktop или Git Credential Manager.

## Как работает
GitHub Actions запрашивает публичную страницу t.me/s/vlg_crime примерно каждые 15 минут (расписание не гарантировано), сохраняет до 300 текстовых публикаций с первой доступной фотографией и публикует сайт. При ошибке сохраняется предыдущая лента. MAX открывается ссылкой, импорт не реализован. Видео и альбомы доступны в оригинале. Категории определяются ключевыми словами. Избранное и тема хранятся на устройстве. Иконка и тематические SVG созданы для проекта. Начальная лента пустая до успешной синхронизации.

Локальный просмотр: `python -m http.server 8000 --directory site`, затем http://localhost:8000. Для загрузки реальных новостей локально: `pip install requests beautifulsoup4`, затем `python scripts/sync.py` из корня проекта.

APK использует WebView с опубликованным сайтом; адрес подставляется при сборке GitHub Actions. Не используйте имя репозитория вида username.github.io (для него нужен другой URL). Сборка и живой импорт в текущей среде не проверены. Для промышленной версии нужны стабильный API, мониторинг, push, релизная подпись и тестирование устройств. Публичный репозиторий содержит опубликованные новости, не добавляйте в него секреты.
