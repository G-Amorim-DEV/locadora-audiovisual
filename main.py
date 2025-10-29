import sys
import os

# Garante que a pasta src seja encontrada
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from locadora import carregar_estoque, Cliente, LocadoraError, salvar_estoque

# ---------------- Programa principal ----------------
if __name__ == "__main__":
    equipamentos = carregar_estoque()
    cliente = Cliente("João Silva", 1)

    print("\n🎥=== LOCADORA DE EQUIPAMENTOS AUDIOVISUAIS ===🎬")

    while True:
        print("\nEquipamentos disponíveis:\n")
        disponiveis = [eq for eq in equipamentos if eq.disponivel]
        for i, eq in enumerate(disponiveis, 1):
            print(f"{i}. {eq.nome} ({eq.tipo}) - R$ {eq.valor_diaria:.2f}/dia")

        escolha = input("\nDigite o número do equipamento para alugar (ou ENTER para finalizar): ").strip()
        if escolha == "":
            break

        try:
            indice = int(escolha) - 1
            if indice < 0 or indice >= len(disponiveis):
                print("❌ Opção inválida.")
                continue

            equipamento = disponiveis[indice]
            dias = int(input(f"Por quantos dias deseja alugar '{equipamento.nome}'? "))
            print(cliente.alugar_equipamento(equipamento, dias))

        except ValueError:
            print("❌ Entrada inválida. Digite um número válido.")
        except LocadoraError as e:
            print("Erro:", e)

    print("\n" + cliente.resumo_locacoes())

    atualizar = input("\nDeseja atualizar o arquivo de estoque (S/N)? ").strip().lower()
    if atualizar == "s":
        salvar_estoque(equipamentos)
    else:
        print("Alterações não salvas.")