# python-rpg-prova

## Descrição do projeto

`python-rpg-prova` é um protótipo simples de RPG em Python que usa a interface gráfica `tkinter`. O jogo apresenta um fluxo narrativo baseado em escolhas do jogador, onde a classe escolhida altera atributos do personagem e influencia os finais possíveis.

## Conceito do código

O jogo é construído com uma arquitetura leve e modular, organizada em quatro componentes principais:

1. `main.py`
   - Ponto de entrada do jogo.
   - Cria e inicia a classe `Game`.

2. `game/engine.py`
   - Responsável por iniciar e reiniciar o jogo.
   - Inicializa o jogador (`Player`) e a interface gráfica (`GameUI`).
   - Define o loop principal do `tkinter`.

3. `game/story.py`
   - Contém a lógica de narrativa e o fluxo das cenas.
   - Define escolhas como explorar ruínas, entrar na caverna ou lutar contra uma criatura.
   - Cada escolha dispara uma função que atualiza o estado do jogo e os botões exibidos.
   - Finalizações diferentes são apresentadas de acordo com as decisões do jogador e o inventário.

4. `game/player.py`
   - Modelo de personagem do jogador.
   - A classe do personagem (`Guerreiro`, `Defensor`, `Mago`) define `vida` e `inventário` iniciais.
   - Essas propriedades influenciam o resultado de eventos no enredo.

5. `game/ui.py`
   - Implementa a interface gráfica usando `tkinter`.
   - Exibe texto narrativo, status do personagem e botões de escolha.
   - Atualiza dinamicamente a interface conforme o jogador avança.

6. `game/cutscene.py`
   - Fornece o efeito de texto animado para as cenas.
   - Faz o texto aparecer letra a letra para dar mais imersão.

## Como jogar

1. Execute o arquivo principal:

```bash
python main.py
```

2. Escolha uma classe de personagem:
   - `Guerreiro` (Espada)
   - `Defensor` (Escudo)
   - `Mago` (Cajado)

3. Acompanhe a narrativa e escolha entre as opções apresentadas.

4. O resultado depende de:
   - classe escolhida
   - itens no inventário
   - decisões tomadas durante o jogo

## Principais características

- RPG narrativo com diferentes finais.
- Interface gráfica simples em `tkinter`.
- Sistema de classes com atributos de vida e inventário.
- Fluxo baseado em funções de cenas e decisões.
- Animação de texto para maior imersão.

## Estrutura do projeto

- `main.py` — ponto de entrada do jogo.
- `game/engine.py` — motor do jogo e controle de inicialização.
- `game/story.py` — narrativa e lógica das cenas.
- `game/player.py` — definição do personagem.
- `game/ui.py` — interface gráfica.
- `game/cutscene.py` — animação de texto.

## Possíveis melhorias

- adicionar combate com dados e atributos adicionais.
- incluir inventário mais rico e itens múltiplos.
- criar mais cenas e ramificações narrativas.
- implementar salvamento/recuperação de progresso.
- aprimorar design visual do `tkinter`.
