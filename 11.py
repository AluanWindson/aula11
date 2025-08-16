from funcao5 import converter_metros_para_centimetros
from funcao6 import calcular_area_circulo
from funcao7 import calcular_area_quadrado

def menu():
    while True:
        print('\n  Menu de Opções:')
        print('1 - Converter metros para centímetros')
        print('2 - Calcuar area do Círculo')
        print('3 - Calcular área do Quadrado')
        print('0 - Sair')

        opcao = input('\n Escolha uma opção: ')

        if opcao == '1': 
            converter_metros_para_centimetros()
            
        elif opcao == '2':
            calcular_area_circulo()
            
        elif opcao == '3':
            calcular_area_quadrado()
            
        elif opcao == '0':
            print("Saindo.")
            break
        else:
            print("Opção inválida. Tente novamente.")
            print("----------")

#Iniciar Menu
if __name__ == '__main__':
 menu()