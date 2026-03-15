# ARQUIVO DE LÓGICA DA SIMULAÇÃO



# -- Se eu fosse simular um simulador de evolução dos genes na vida real, o que eu faria?
# Passo 1: Criar um cenário e suas regras para acomodar minha simulação [X]
# Passo 2: Definir meus elementos e coloca-los no cenário
# Passo 3: Criar as mecânicas do jogo para que os elementos serem atraidos e repelidos um pelos outros [X]
# Passo 4: Criar um sistema onde quando eles colidem, se forem de diferentes sinais eles grudam em uma única molécula. [X]
# Passo 5: Criar a lógica da molécula [X]
# Passo 6: Verificar e corrigir todos os possiveis bugs
# Passo 7: Otimizar e comentar o código todo
# Passo final: Documentar todo o código de acordo com a norma ABNT declarando a instituição como minha antiga escola.



# -- A que ponto algo é uma molécula?
# Seria mais fácil considerar tudo como moléculas e apenas a unir, do que considerar "Elementos" e "Moléculas" como algo separado.
# Nota adiconal: É melhor eu fazer a classe elemento para inserir na molécula ou simplesmente uma string? Eu não sei.


# -- Eu deveria colocar a administração do cenário na classe Program?
# É muito provável que caso eu faça isso, eu tenha que tratar o cenário com atualização própia, o que aumenta a complexidade do código.
# Entretanto, caso eu faça isso seria também uma cajadada que mata dois coelhos.

import random as r


class Filtro():
    def __init__(self,verificacao=None):
        self.verificacao = verificacao

    def verificar_instancia(self,arg):
        if isinstance(arg,self.verificacao): return True
        else: return False

    # Capaz de verificiar mais de uma instância por vez.
    def verificar_instancias(self,arg:list):
        for item in arg:
            if not isinstance(item,self.verificacao): return False
        return True
    
    def verificar_item(self,arg):
        if arg == self.verificacao: return True
        else: return False

    def verificar_morte(self,arg):
        if not isinstance(arg,Molecula): return False

        if arg.energia <= 0 and len(arg.elementos) >= 2: return True
        else: return False

def e_dobro(lista_a:list,lista_b:list):
    if len(lista_a) < len(lista_b)*2: return False
    
    




def ordenar(lista:list,decrescente:bool=False):
        saida = []
        for _ in range(len(lista)-1,-1,-1):
            maior = max(lista)
            saida.append(maior)
            lista.remove(maior)

        if not decrescente: saida.reverse()
        return saida

class Elemento():
    def __init__(self,tipo:str,carga:int,entradas_totais:int):
        self.tipo = tipo
        self.entradas_totais = entradas_totais
        self.carga = carga
        self.pai = None

    def instancia_em_molecula(self,instancia) -> bool:
        if self.pai: return True if instancia in self.pai.elementos else False
        else: return False

    def usar(self):
        pass

    def pode_usar(self,quantia=1):
        if self.instancia_em_molecula(Elemento_B):

            # Saida é uma lista
            saidas = self.pai.saidas[id(self)]
            if not isinstance(saidas,list): return

            while saidas < quantia:
                saidas.append(0)
            while saidas > quantia:
                saidas.pop()

            return saidas

# Elemento atrativo ativo
class Elemento_A(Elemento):
    def __init__(self):
        super().__init__('A',-1,1)
    
    def usar(self):
        saidas = self.pode_usar()
        if 1 in saidas:
            if self.pai.carga == self.pai.carga_inicial: self.pai.carga *= 10
            self.energia -= 1
        else:
            self.pai.carga = self.pai.carga_inicial

# Elemento cérebro ativo
class Elemento_B(Elemento):
    def __init__(self):
        super().__init__('B',-1)

    def usar(self): ...
        
        

# Elemento inversor ativo
class Elemento_C(Elemento):
    def __init__(self):
        super().__init__('C',1)

    def usar(self):
        saidas = self.pode_usar()
        if 1 in saidas:
            if self.pai.carga == self.pai.carga_inicial: self.pai.carga *= -1
            self.energia -= 1
        else:
            self.pai.carga = self.pai.carga_inicial

# Elemento bateria passivo
class Elemento_D(Elemento):
    def __init__(self):
        super().__init__('D',1)

# Elemento motor ativo
class Elemento_E(Elemento):
    def __init__(self):
        super().__init__('E',-1)

    def usar(self):
        saidas = self.pode_usar()
    
        if not saidas: return

        # vx, vy, rx, ry: V = Velocidade, R = Reverso.
        # 1, 1, 0, 0 = x+1 y+1. -- 1, 1, 1, 1 = x-1 y-1.
        # 0, 0: se o ínicio do input for 0, 0, então o valor é 0 automaticamente.

        vx, vy, rx, ry = saidas

        if rx >= 1: vx *= -1
        if ry >= 1: vy *= -1

        self.pai.velo_x += vx * 10
        self.pai.velo_y += vy * 10



# Elemento sensor ativo
class Elemento_F(Elemento):
    def __init__(self):
        super().__init__('F',1)

    def usar(self):
        # Basicamente, basta pegar a distância.
        saidas = self.pode_usar()
        if 1 in saidas:
            proximo = self.pai.programa.verificar_distancias(self.pai,10)
            
            px, py, rx, ry = 0, 0, 0, 0

            if self.pai.pos_x > proximo.pos_x: px, rx = 1, 0
            elif self.pai.pos_x < proximo.pos_x: px, rx = 1, 1
            else: px, rx = 0, 0

            if self.pai.pos_y > proximo.pos_y: py, ry = 1, 0
            elif self.pai.pos_y < proximo.pos_y: py, ry = 1, 1
            else: py, ry = 0, 0

            self.pai.entradas[id(self)] = [px,py,rx,ry]

# Elemento de geração a luz solar passivo
class Elemento_G(Elemento):
    def __init__(self):
        super().__init__('G',-1)

# Elemento de reprodução ativo
# Ao ser ativado, espera que a célula ganhe todos os elementos presentes nela para separar isso em uma nova molécula.
class Elemento_H(Elemento):
    def __init__(self):
        super().__init__('H',1)

    def usar(self):
        saidas = self.pode_usar()
        if 1 in saidas and not self.pai.reproduzindo:
            self.pai.elementos_salvos = self.pai.elementos.copy()
            self.pai.reproduzindo = True

        if self.pai.reproduzindo:
            pode_reproduzir = e_dobro(self.pai.elementos,self.pai.elementos_salvos)
            if not pode_reproduzir: return

            Nova_molecula = self.pai.reproduzir(self.pai.elementos,self.pai.elementos_salvos)
            self.pai.programa.objetos.append(Nova_molecula)

            self.pai.elementos = self.pai.elementos_salvos # Faz a molécula voltar ao estágio padrão.
            self.pai.elementos_salvos = []



# Elemento passivo na resistência da molécula
class Elemento_I(Elemento):
    def __init__(self):
        super().__init__('I',-1)


# Elemento de ataque ativo.
class Elemento_J(Elemento):
    def __init__(self):
        super().__init__('J',1)

    def usar(self):
        
        # Primeiro, verificiamos se a molécula possui um cérebro.
        # Segundo (Se sim), verificamos se a molécula foi ativa pelas saidas do cérebro.
        # Segunddo (Se não), criamos um valor randomico para se será ativado ou não.
        saidas, colidivel = self.pode_usar(), self.pai.programa.verificar_distancias(self)

        # Terceiro, verificamos se a molácula pode ser usada, se não, apenas retornamos
        if not 1 in saidas: return

        # Definindo a lógica

        # Primeiro, o sistema deve verificar se há outras moléculas na proximidade(2 unidades), caso não retornamos.
        if colidivel == None: return

        # Segundo , o sistema vai verificar se a quantidade de Elemento J na própria molécula é maior que a quantidade de Elemento B na outra, se não, também retornamos.
        filtro_proprio = Filtro(Elemento_J)
        filtro_colidivel = Filtro(Elemento_I)
        if len(list(filter(filtro_colidivel.verificar_instancia,colidivel.elementos))) < len(list(filter(filtro_proprio.verificar_instancia,self.pai.elementos))): return

        # Terceiro, o sistema vai comer aquela molécula.
        if colidivel in self.pai.programa.objetos:
            self.pai.energia += colidivel.energia + 10 # Bonus grátis de 10.
            self.pai.programa.objetos.remove(colidivel)
            self.pai.atualizar()
        else: return

LISTA_ELEMENTOS = [Elemento_A,Elemento_B,Elemento_C,Elemento_D,Elemento_F,Elemento_G,Elemento_H,Elemento_I,Elemento_J]

class Molecula():
    def __init__(self, elementos:list[Elemento], pos_x:float=0, pos_y:float=0, velo_x:float=0, velo_y:float=0):

        self.programa = None # Definição do Programa

        # Definição das posições
        self.pos_x, self.pos_y = pos_x, pos_y

        # Definição das velocidades
        self.velo_x, self.velo_y = velo_x, velo_y

        # Definições associadas a elementos
        self.reproduzindo = False
        self.elementos_salvos = []
        self.entradas = {}
        self.saidas = {}
        self.processando = {}
        self.elementos = elementos # Elementos na lista
        self.tamanho = len(elementos)
        self.energia = 0
        self.carga_incial = 0

        for i in self.elementos:
            self.carga_incial += i.carga
            i.pai = self
        
        self.carga = self.carga_incial

    @property
    def carga_total(self):
        return sum([e.carga for e in self.elementos])
    
    @property
    def decomposicao(self):
        return [Molecula([i],self.pos_x,self.pos_y,velo_x=r.randrange(-1,2),velo_y=r.randrange(-1,2)) for i in self.elementos]

    def atualizar(self):
        self.carga_inicial = 0
        if len(self.elementos) != self.tamanho:
            for elemento in self.elementos:
                self.carga_inicial += elemento.carga
                self.entradas.setdefault(id(elemento),0)
                self.saidas.setdefault(id(elemento),0)

    def mover(self):

        self.pos_x += self.velo_x
        self.pos_y += self.velo_y

        # Atrito
        self.velo_x *= 0.98
        self.velo_y *= 0.98

    def reproduzir(self, elementos:list, elementos_salvos:list):

        elementos_filho = []
        elementos_copia = elementos.copy()
        for i in elementos_salvos:
            if i in elementos_copia:
                elementos_filho.append(i)
                elementos_copia.remove(i)
        
        return Molecula(elementos_filho,self.pos_x+r.randrange(-10,11),self.pos_y+r.randrange(-10,11),r.randrange(-10,11),r.randrange(-10,11))

class Programa():
    def __init__(self, objetos:list[Molecula]=[], tempo:int=0, largura:int=1000, altura:int=800, ticks:int=60, dia:bool=True, verao:bool=True, energia:float=0, cor_fundo:tuple[int,int,int]=(0,0,0), cor_dia:tuple[int,int,int]=(65, 135, 245), cor_noite:tuple[int,int,int]=(10, 30, 60)):
        self.energia = energia # Definição da energia inicial no mapa
        self.objetos = objetos # Definição dos objetos no mapa
        self.em_foco = None # Define o objeto em foco atualmente
        for obj in self.objetos: obj.programa = self

        # Definições de cor
        self.cor_fundo, self.cor_dia, self.cor_noite = cor_fundo, cor_dia, cor_noite

        # Definições de Tempo
        self.tempo, self.ticks, self.dia, self.verao = tempo, ticks, dia, verao

        # Definições de tamanho da Tela
        self.largura, self.altura = largura, altura

    def verificar_clique(self, mouse_x, mouse_y):
        for obj in self.objetos:
            # Cálculo da distância entre o mouse e o centro da molécula
            distancia = ((obj.pos_x - mouse_x)**2 + (obj.pos_y - mouse_y)**2)**0.5
            
            # Se o clique foi a menos de 10 pixels do centro (ajuste conforme o tamanho visual)
            if distancia < 15: 
                self.em_foco = obj  # Retorna a molécula clicada
                return
        self.em_foco = None

    def calcular_distancias(self, elemento_a:Molecula, elemento_b:Molecula):
            delta_x = elemento_a.pos_x - elemento_b.pos_x
            delta_y = elemento_a.pos_y - elemento_b.pos_y
            distancia = (delta_x**2+delta_y**2)**0.5

            return (distancia,[delta_x,delta_y])

    def verificar_distancias(self, elemento_a:Molecula, verificador:float=2):
        distancias_totais = []
        for elemento in self.objetos:
            if elemento_a == elemento: continue

            delta_x = elemento.pos_x - elemento_a.pos_x
            delta_y = elemento.pos_y - elemento_a.pos_y

            distancia = (delta_x**2+delta_y**2)**0.5
            distancias_totais.append([distancia,elemento])

        distancias_totais = ordenar(distancias_totais)
        for i in distancias_totais:
            if verificador > i[0]: return i[1]
        return None    

    def atualizar(self, tempo_dia:int=60, tempo_estacao:int=30, const_k:float=-1):
        # Basicamente, essa função pega todos os elementos do programa e os atualiza.

        # Atualizações do Tempo
        if self.tempo % tempo_dia == 0: # Verifica se já se passou tempo o sulficiente para trocar de dia para noite ou noite para dia
            if (self.tempo // tempo_dia) % 2 == 0: # Verifica se é de dia (se é par)
                self.dia = True
                self.cor_fundo = self.cor_dia
            elif (self.tempo // tempo_dia) % 2 != 0: # Verifica se é de noite (se é impar)
                self.dia = False
                self.cor_fundo = self.cor_noite

        if self.tempo % (tempo_dia*tempo_estacao) == 0: # Verifica se já se passou tempo o sulficiente para trocar de verão para inverno ou inverno para verão
            if (self.tempo // (tempo_dia*tempo_estacao)) % 2 == 0: # Verifica se é verão (se é par)
                self.verao = True
            elif (self.tempo // (tempo_dia*tempo_estacao)) % 2 != 0: # Verifica se é inverno (se é impar)
                self.verao = False
        
        self.tempo += 1

        colisao = []
        for objeto in self.objetos:
            

            if not Elemento_D in objeto.elementos: objeto.energia = 0
            elementos_g = Filtro(Elemento_G)
            if self.dia and Elemento_G in objeto.elementos: objeto.energia += 5 * len(list(filter(elementos_g.verificar_instancias,objeto.elementos)))

            for verificador in self.objetos:
                if objeto == verificador: continue
                distancia, deltas = self.calcular_distancias(objeto,verificador)

                F = const_k * ((objeto.carga * verificador.carga)) / max(distancia**2,2)
                if distancia < 2: colisao.append((objeto,verificador))
                
                objeto.velo_x += F * (deltas[0]/distancia)
                objeto.velo_y += F * (deltas[1]/distancia) 

            objeto.mover()

        processados = set()
        for obj, ver in colisao:

            if id(obj) in processados or id(ver) in processados: continue

            obj.energia += 3
            if ver in self.objetos:
                obj.elementos.extend(ver.elementos)
                obj.atualizar()
                obj.velo_x += ver.velo_x
                obj.velo_y += ver.velo_y
                self.objetos.remove(ver)
                processados.add(id(obj))
                processados.add(id(ver))

        # Verificação energética
        filtro_mortes = Filtro()
        mortos = list(filter(filtro_mortes.verificar_morte,self.objetos))
        for obj in mortos:
            self.objetos.extend(obj.decomposicao)
            self.objetos.remove(obj)


def gerar_elementos(quantia:int,range_x:list=[0,1000],range_y:list=[0,1000]):

    if len(range_x) != 2 or len(range_y) != 2:
        print("Opa, tem coisa errada ai")
        return

    for _ in range(0,quantia):
        m = Molecula([r.choice(LISTA_ELEMENTOS)()],r.randrange(range_x[0],range_x[1]+1),r.randrange(range_y[0],range_y[1]+1))
        yield m

def gerar_elemento(tempo,delay:int=30,range_x:list=[0,1000],range_y:list=[0,1000]):

    if tempo % delay != 0: return

    if len(range_x) != 2 or len(range_y) != 2:
        print("Opa, tem coisa errada ai")
        return
    
    m = Molecula([r.choice(LISTA_ELEMENTOS)()],r.randrange(range_x[0],range_x[1]+1),r.randrange(range_y[0],range_y[1]+1))
    return m

# Área de teste
if __name__ == "__main__": 
    

    
    
    
    
    pass