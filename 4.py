def calcular_media_notas():

    notas = []

    for i in range(1, 5):

        nota = float(input(f'digite a {i}ª nota bimestral: '))
        notas.append(nota)
        
    media = sum(notas) / len(notas)
    print(f'A média das notas informadas é: {media:.2f}')


    #corpo do programa
    calcular_media_notas() 