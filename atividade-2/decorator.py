class Cartola:
    def __init__(self): 
        self.ingredientes = "Banana, queijo e canela"
    
    def obter_custo(self): 
        return 15.0

class Tapioca:
    def __init__(self): 
        self.ingredientes = "Coco e queijo coalho"
    
    def obter_custo(self):
        return 10.0

class AdicionalDecorator:
    def __init__(self, prato_base):
        self.prato_base = prato_base

    @property
    def ingredientes(self):
        return self.prato_base.ingredientes

    def obter_custo(self):
        return self.prato_base.obter_custo()

class ComMel(AdicionalDecorator):
    @property
    def ingredientes(self):
        return self.prato_base.ingredientes + " + Mel de Engenho"

    def obter_custo(self):
        return self.prato_base.obter_custo() + 2.0

class ComQueijoExtra(AdicionalDecorator):
    @property
    def ingredientes(self):
        return self.prato_base.ingredientes + " + Dobro de Queijo"

    def obter_custo(self):
        return self.prato_base.obter_custo() + 4.0

class Restaurante:
    def cozinha(self, pedido):
        cardapio = {"cartola": Cartola, "tapioca": Tapioca}
        if pedido in cardapio:
            return cardapio[pedido]()
        return None 

class Cliente:
    def __init__(self):
        self.nome = "Alessandra"

    def fazer_pedido(self, prato, item_nome):
        print(f"{self.nome} pediu {item_nome}: {prato.ingredientes} | Total: R${prato.obter_custo():.2f}")

rest = Restaurante()
cli = Cliente()

tapioca = rest.cozinha("tapioca")
cli.fazer_pedido(tapioca, "Tapioca Simples")

cartola = rest.cozinha("cartola")
cartola_com_mel = ComMel(cartola)
cli.fazer_pedido(cartola_com_mel, "Cartola com Mel")

tapioca_especial = ComQueijoExtra(ComMel(rest.cozinha("tapioca")))
cli.fazer_pedido(tapioca_especial, "Tapioca Especial de Olinda")