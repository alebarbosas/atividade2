class Cartola:
    def __init__(self): 
        self.ingredientes = "Banana, queijo e canela"

class Tapioca:
    def __init__(self): 
        self.ingredientes = "Coco e queijo coalho"

class BoloDeRoloExterno:
    def __init__(self):
        self.componentes = "Massa fina e goiabada derretida"

class BoloDeRoloAdapter:
    """Traduz 'componentes' para 'ingredientes' para não quebrar o Restaurante"""
    def __init__(self, bolo_externo):
        self.bolo_externo = bolo_externo

    @property
    def ingredientes(self):
        return self.bolo_externo.componentes

class Restaurante:
    def __init__(self):
        self.nome = "Casa de Taipa"
        self.local = "Sítio Histórico de Olinda"

    def cozinha(self, pedido):
        if pedido == "cartola":
            return Cartola()
        elif pedido == "tapioca":
            return Tapioca()
        elif pedido == "bolo":
            externo = BoloDeRoloExterno()
            return BoloDeRoloAdapter(externo)
        
        return None 

class Cliente:
    def __init__(self):
        self.nome = "Alessandra"

    def fazer_pedido(self, rest, item):
        prato = rest.cozinha(item) 
    
        if prato:
            print(f"{self.nome} pediu {item}: {prato.ingredientes}")
        else:
            print(f"Desculpe, {item} está em falta.")

rest = Restaurante()
cli = Cliente()

cli.fazer_pedido(rest, "cartola")
cli.fazer_pedido(rest, "tapioca")
cli.fazer_pedido(rest, "bolo") 