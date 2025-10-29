import json
import os
from datetime import datetime

# ---------------- Exceções ----------------
class LocadoraError(Exception):
    pass

class LimiteLocacoesExcedidoError(LocadoraError):
    pass

class EquipamentoIndisponivelError(LocadoraError):
    pass

class DevolucaoInvalidaError(LocadoraError):
    pass


# ---------------- Classe base ----------------
class Equipamento:
    MULTA_POR_DIA = 5.0

    def __init__(self, nome, serial, valor_diaria, tipo):
        self.nome = nome
        self.serial = serial
        self.valor_diaria = valor_diaria
        self.tipo = tipo
        self.disponivel = True
        self.data_locacao = None
        self.dias_previstos = 0

    def alugar(self, dias):
        if not self.disponivel:
            raise EquipamentoIndisponivelError(
                f"O equipamento '{self.nome}' ({self.tipo}) não está disponível."
            )
        self.disponivel = False
        self.data_locacao = datetime.now()
        self.dias_previstos = dias

    def devolver(self):
        if self.disponivel:
            raise DevolucaoInvalidaError(f"O equipamento '{self.nome}' não está alugado.")
        self.disponivel = True
        self.data_locacao = None
        self.dias_previstos = 0

    def __str__(self):
        status = "Disponível" if self.disponivel else "Indisponível (alugado)"
        return f"{self.nome} ({self.tipo}) - R$ {self.valor_diaria:.2f}/dia [{status}]"


# ---------------- Classes específicas ----------------
class Camera(Equipamento): pass
class Lente(Equipamento): pass
class Tripé(Equipamento): pass
class Gimbal(Equipamento): pass
class Drone(Equipamento): pass
class Microfone(Equipamento): pass
class GravadorDeAudio(Equipamento): pass
class MesaDeAudio(Equipamento): pass
class Iluminacao(Equipamento): pass
class MonitorDeVideo(Equipamento): pass
class Cabo(Equipamento): pass
class Bateria(Equipamento): pass
class CartaoDeMemoria(Equipamento): pass
class Softbox(Equipamento): pass
class ControladoraDeLuz(Equipamento): pass


# ---------------- Cliente ----------------
class Cliente:
    LIMITE_LOCACOES = 10

    def __init__(self, nome, id_cliente):
        self.nome = nome
        self.id = id_cliente
        self.equipamentos_locados = []

    def alugar_equipamento(self, equipamento, dias):
        if len(self.equipamentos_locados) >= self.LIMITE_LOCACOES:
            raise LimiteLocacoesExcedidoError(
                f"{self.nome} excedeu o limite de {self.LIMITE_LOCACOES} locações."
            )
        equipamento.alugar(dias)
        self.equipamentos_locados.append(equipamento)
        total = equipamento.valor_diaria * dias
        return f"{self.nome} alugou '{equipamento.nome}' por {dias} dia(s) — Total: R$ {total:.2f}"

    def devolver_equipamento(self, equipamento):
        if equipamento not in self.equipamentos_locados:
            raise DevolucaoInvalidaError(
                f"O equipamento '{equipamento.nome}' não está locado por {self.nome}."
            )
        equipamento.devolver()
        self.equipamentos_locados.remove(equipamento)

    def resumo_locacoes(self):
        if not self.equipamentos_locados:
            return "Nenhum equipamento alugado."
        linhas = [f"Resumo das locações de {self.nome}:"]
        total_geral = 0
        for eq in self.equipamentos_locados:
            total = eq.valor_diaria * eq.dias_previstos
            total_geral += total
            linhas.append(f" - {eq.nome} ({eq.tipo}) — {eq.dias_previstos} dia(s): R$ {total:.2f}")
        linhas.append(f"\nTOTAL GERAL: R$ {total_geral:.2f}")
        return "\n".join(linhas)



# ---------------- Funções utilitárias ----------------
def carregar_estoque(caminho_json=None):
    if caminho_json is None:
        caminho_json = os.path.join(os.path.dirname(__file__), "estoque.json")

    with open(caminho_json, "r", encoding="utf-8") as f:
        dados = json.load(f)

    tipo_para_classe = {
        "Câmera": Camera,
        "Lente": Lente,
        "Tripé": Tripé,
        "Gimbal": Gimbal,
        "Drone": Drone,
        "Microfone": Microfone,
        "Gravador de Áudio": GravadorDeAudio,
        "Mesa de Áudio": MesaDeAudio,
        "Iluminação": Iluminacao,
        "Monitor de Vídeo": MonitorDeVideo,
        "Cabo": Cabo,
        "Bateria": Bateria,
        "Cartão de Memória": CartaoDeMemoria,
        "Softbox": Softbox,
        "Controladora de Luz": ControladoraDeLuz
    }

    equipamentos = []
    for item in dados:
        classe = tipo_para_classe.get(item["tipo"], Equipamento)
        eq = classe(item["nome"], item["serial"], item["valor_diaria"], item["tipo"])
        eq.disponivel = item["disponivel"]
        equipamentos.append(eq)
    return equipamentos


def salvar_estoque(equipamentos, caminho_json="estoque.json"):
    dados = []
    for eq in equipamentos:
        dados.append({
            "nome": eq.nome,
            "tipo": eq.tipo,
            "serial": eq.serial,
            "valor_diaria": eq.valor_diaria,
            "disponivel": eq.disponivel
        })
    with open(caminho_json, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)
    print("\n📦 Arquivo 'estoque.json' atualizado com sucesso!")