#  Online Shop

Простой и современный интернет-магазин на Flask с системой оплаты через Fondy.

## Возможности

-  **Каталог товаров** - красивый grid с карточками товаров
-  **Система оплаты** - интеграция с Fondy для приема платежей
-  **Управление товарами** - добавление новых товаров через админку
-  **Адаптивный дизайн** - работает на всех устройствах
-  **Современный UI** - чистый и привлекательный интерфейс
-  **Безопасность** - защищенные транзакции

## Технологии

- **Backend:** Flask, Flask-SQLAlchemy
- **Frontend:** Bootstrap 5, Jinja2
- **Database:** SQLite
- **Payment:** Fondy API
- **Python:** 3.13

## Быстрый старт

### 1. Клонирование и настройка
```
git clone <your-repo-url>
cd OnlineShop
python -m venv venv
source venv/bin/activate  # Linux/Mac
# или
venv\Scripts\activate     # Windows
```

### 2. Установка зависимостей
```
pip install -r requirements.txt
```

### 3. Настройка базы данных
```
python create_db.py
```

### 4. Запуск приложения
```
python run.py
```

### 5. Открыть в браузере
```
http://localhost:5000
```
