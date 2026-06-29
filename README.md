# Интернет-магазин: корзины с позициями

Развитие магазина: корзина хранит позиции с количеством товара. Промежуточная модель связи, расширенная админка и тесты.

## Стек
Python 3, Django 5.1, SQLite.

## Запуск
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata fixtures/store.json
python manage.py runserver
```
Список корзин: http://127.0.0.1:8000/carts/

## Тесты
```
python manage.py test
```

## Что внутри
- Модели `Customer`, `Product`, `Cart`, `CartItem`.
- Связь ManyToMany через промежуточную модель `CartItem` с полем количества.
- Один товар в корзине не дублируется (`unique_together`).
- Методы: сумма позиции, всего единиц, итоговая стоимость.
- Админка: позиции редактируются внутри корзины (inline), бейдж активности, группировка полей.
- Тесты бизнес-логики корзины.

Для доступа в админку создайте пользователя: `python manage.py createsuperuser`.
