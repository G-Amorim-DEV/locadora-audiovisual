# test_locadora.py
import pytest
from datetime import datetime, timedelta
from locadora import (
    Equipamento, Cliente,
    EquipamentoIndisponivelError,
    LimiteLocacoesExcedidoError,
    DevolucaoInvalidaError
)

class TestLocadora:

    def test_alugar_e_devolver(self):
        eq = Equipamento("Lente 50mm", "L-001", 30.00, "Lente")
        assert eq.disponivel is True

        eq.alugar(3)
        assert eq.disponivel is False

        eq.devolver()
        assert eq.disponivel is True

    def test_alugar_equipamento_indisponivel(self):
        eq = Equipamento("Câmera Sony", "C-001", 50.00, "Câmera")
        eq.alugar(2)
        with pytest.raises(EquipamentoIndisponivelError):
            eq.alugar(1)

    def test_cliente_alugar_e_devolver(self):
        cliente = Cliente("Carlos", 1)
        eq = Equipamento("Microfone", "M-001", 20.00, "Microfone")

        cliente.alugar_equipamento(eq, 3)
        assert eq in cliente.equipamentos_locados

        cliente.devolver_equipamento(eq)
        assert eq not in cliente.equipamentos_locados
        assert eq.disponivel is True

    def test_limite_locacoes_cliente(self):
        cliente = Cliente("Ana", 2)
        cliente.LIMITE_LOCACOES = 2  
        eqs = [Equipamento(f"Equip {i}", str(i), 10.00, "Outro") for i in range(3)]
        cliente.alugar_equipamento(eqs[0], 2)
        cliente.alugar_equipamento(eqs[1], 3)

        with pytest.raises(LimiteLocacoesExcedidoError):
            cliente.alugar_equipamento(eqs[2], 1)

    def test_devolver_equipamento_nao_locado(self):
        cliente = Cliente("Pedro", 3)
        eq1 = Equipamento("Luz", "L-005", 20.00, "Iluminação")
        eq2 = Equipamento("Cabo", "CB-006", 5.00, "Cabo")

        cliente.alugar_equipamento(eq1, 2)
        with pytest.raises(DevolucaoInvalidaError):
            cliente.devolver_equipamento(eq2)

    def test_resumo_locacoes(self):
        cliente = Cliente("Marina", 4)
        eq1 = Equipamento("Câmera Canon R6", "C-001", 80.0, "Câmera")
        eq2 = Equipamento("Lente 50mm f1.4", "L-002", 40.0, "Lente")

        cliente.alugar_equipamento(eq1, 2)
        cliente.alugar_equipamento(eq2, 3)

        resumo = cliente.resumo_locacoes()
        assert "Câmera Canon R6" in resumo
        assert "Lente 50mm f1.4" in resumo
        assert "TOTAL GERAL" in resumo
