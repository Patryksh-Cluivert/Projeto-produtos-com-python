import json

class AbstractCrud:
    def detalhar(self):
        return self.__dict__
    
    
    @classmethod
    def consultarArquivo(cls, item = None):
        try:
            with open(cls.arquivo, 'r') as file:
                lista = json.load(file)
                return lista[item] if isinstance(item, int) else lista
                '''
                if isinstance(item, int):
                    return lista[item]
                else:
                    return lista
                '''
        except Exception:
            return []
        

    def inserir(self):
        lista = self.consultarArquivo()

        lista.append(self.detalhar())

        self.__gravarArquivo(lista)


    def alterar(self,item):
        lista = self.consultarArquivo()

        lista[item] = self.detalhar()

        self.__gravarArquivo(lista)

    
    @classmethod
    def excluir(cls, item):
        lista = cls.consultarArquivo()
        del lista[item]
        
        with open(cls.arquivo, 'w') as file:
            json.dump(lista, file, indent=4)

        print('Operação realizada')


    def __gravarArquivo(self, lista):
        with open(self.arquivo, 'w') as file:
            json.dump(lista, file, indent=4)

        print('Operação realizada')   


    @classmethod
    def listarTodos(cls):
        lista = cls.consultarArquivo()

        for i, p in enumerate(lista):
            print(i, '-', p)