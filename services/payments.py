def create_payment(user_id, amount, total, method):
    # Здесь интеграция с платёжной системой
    # Заглушка: вернем реквизиты для оплаты
    if method == "spb":
        return "Реквизиты СПБ: 1234567890123456"
    else:
        return "Реквизиты карты: 9876543210987654"