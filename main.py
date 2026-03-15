# ARQUIVO GRÁFICO DE SIMULAÇÃO
import pygame as pg
import source as s
from os import system
system("cls")

def simulacao_principal():
    
    # Configurações pré-gráficas
    PROGRAMA = s.Programa([obj for obj in s.gerar_elementos(100)])
    DISPLAY = ""
    clicado = None
    info_padrao = "Nenhuma molécula/elemento foi selecionado"

    pg.init() # Init da biblioteca pygame
    pg.display.set_caption("SIMULADOR DE EVOLUÇÃO GENÉTICA") # Titulo da simulação

    TELA = pg.display.set_mode((PROGRAMA.largura,PROGRAMA.altura)) # Definição da Tela
    RELOGIO = pg.time.Clock() # Definição do Relógio

    # Loop principal
    rodando = True
    while rodando:

        info_geral = f"TEMPO: {PROGRAMA.tempo}. DIA: {PROGRAMA.tempo // 120}. ESTAÇÃO: {"Verão" if (PROGRAMA.tempo // (30*120) % 2 == 0) else "Inverno"}."
        info_especifica = info_padrao

        if PROGRAMA.em_foco: info_especifica = f"COMPOSIÇÃO: {[f'{i.tipo} - {i.carga}' for i in PROGRAMA.em_foco.elementos]}. ENERGIA: {PROGRAMA.em_foco.energia}. ENTRADAS: {PROGRAMA.em_foco.entradas}. SAIDAS: {PROGRAMA.em_foco.saidas}. EM_PROCESSO: {PROGRAMA.em_foco.processando}."
        else: info_especifica = info_padrao

        DISPLAY = f"""{info_geral} -- {info_especifica}\r"""
        print(DISPLAY,end='')
        PROGRAMA.atualizar()

        novo_objeto = s.gerar_elemento(PROGRAMA.tempo)
        if novo_objeto and PROGRAMA.verao: PROGRAMA.objetos.append(novo_objeto)

        for evento in pg.event.get(): # Verificador de eventos

            # Para desligar o programa quando X na interface for precionado
            if evento.type == pg.QUIT: rodando = False

            # Para funções que não precisam de Spam(Nenhuma ativação enquanto segura a tecla)            
            if evento.type == pg.KEYDOWN:
                if evento.key == pg.K_ESCAPE: print("ESC")

            if evento.type == pg.MOUSEBUTTONDOWN:
                mx, my = pg.mouse.get_pos()
                system("cls")
                PROGRAMA.verificar_clique(mx,my)

        # Para funções que precisam de Spam(Várias ativações enquanto segura a tecla)
        teclas = pg.key.get_pressed() # Verificador especifico para teclas



        # Para desenhos na tela do programa
        TELA.fill((PROGRAMA.cor_fundo))

        # Para desenhar objetos na tela
        for objeto in PROGRAMA.objetos:
            pg.draw.circle(TELA,(255,255,255),(objeto.pos_x,objeto.pos_y),2)

        # Para atualização da tela
        pg.display.flip()
        RELOGIO.tick(PROGRAMA.ticks)

    pg.quit() # Desliga o pygame


if __name__ == "__main__":
    simulacao_principal()