class UserService:
    def validate_user(self, user_id):
        return user_id is not None


class OrderService:
    def __init__(self, user_service):
        self.user_service = user_service

    def confirm_order(self, user_id, product_id):
        if not self.user_service.validate_user(user_id):
            return "Usuário inválido"

        print(f"Pedido do produto {product_id} para o usuário {user_id} confirmado.")
        return "Pedido confirmado com sucesso"


user_service = UserService()

order_service = OrderService(user_service)

resultado = order_service.confirm_order(1, 101)

print(resultado)


def process_order(user_id, product_id, payment_info):
    if not (user_id and product_id and payment_info):
        return "Dados inválidos!"

    print(f"Pedido do produto {product_id} para o usuário {user_id} confirmado.")
    return "Pedido confirmado com sucesso"


resultado = process_order(1, 101, "cartao_credito")

print(resultado)