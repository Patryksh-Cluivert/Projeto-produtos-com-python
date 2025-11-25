from classes.Produto import Produto
from classes.Categorias import Categoria

def menu():
    print()
    print('Escolha uma opção:')
    print('1 - Listar produtos')
    print('2 - Inserir produto')
    print('3 - Alterar produto')
    print('4 - Excluir produto')
    print('0 - Sair')
    print()

menu()
opcao = 1
while opcao != 0:
    menu()
    opcao = int(input('Escolha uma opção:'))
    match opcao:
        case 1:
            print('**************************************************************************************************')
            Produto.listarTodos()
            print('***************************************************************************************************')
        case 2:
            codigo = int(input('Insira o código do produto:'))
            nome = input('Insira o nome do produto:')
            quantidade = int(input('Insira a quantidade do produto:'))
            valor = int(input('Insira o valor do produto:'))
            produto = Produto(codigo, nome, quantidade, valor)
            produto.inserir()

        case 3:
            Produto.listarTodos()
            item = int(input('Qual item deseja alterar? '))
            itemAlterar = Produto.consultarArquivo(item)
            quantidade = int(input('Qual a nova quantidade? '))
            valor = int(input('Qual o novo valor? '))

            produto = Produto(itemAlterar['codigo'], itemAlterar['nome'], quantidade, valor)
            produto.alterar(item)

        case 4:
            Produto.listarTodos()
            item = int(input('Qual item deseja excluir? '))
            Produto.excluir(item)

print()
print('Até a próxima!')