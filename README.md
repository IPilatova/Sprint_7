# Sprint_7

# Проект автоматизации тестирования API учебного сервиса Самокат

1. Основа для написания автотестов — фреймворк pytest + requests.
2. Установить зависимости — pip install -r requirements.txt.
3. Запуск тестов с отчетом Allure — pytest -v --alluredir=target/allure_results
4. Открытие отчета Allure — allure serve target/allure_results
5. Удаление отчета Allure и запуск тестов с отчетом заново — rm -r target/allure_results; pytest -v
   --alluredir=target/allure_results