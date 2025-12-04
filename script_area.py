#variavel que armazena o valor total da somatoria das notas
total = 0

#contador que marca quantas vezes o loop foi repetido
contador = 0

#loop condicional que repete 10 vezes, adicionando a nota digitada no total de notas a cada repetição
while contador <10:
    
    #input de nota do usuário
    nota = input("digite a nota seguinte: ")

    #checagem que garente que o input do usuario é um valor valido para este script
    #checando se ele é um numero inteiro entre 1 e 10
    if nota not in "1234567890":
        print("digite um valor válido, sendo ele um numero inteiro entre 1 e 10")    
    else:
        #converte o valor do input "string" para "int"
        total += int(nota)
        #adiciona 1 ao contador
        contador += 1

#calcula a media das notas
media = total/10

#imprime o resultado
print("a media das suas notas foi: ", media)
