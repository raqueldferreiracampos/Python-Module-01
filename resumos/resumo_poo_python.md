# Resumo de Estudo — Programação Orientada a Objetos em Python
### (baseado nos exercícios "Code Cultivation")

Este resumo segue a progressão dos exercícios (ex0 → ex6) e explica **o conceito**,
**porque é importante**, e mostra **exemplos reais tirados do teu código**. O objetivo
não é decorar sintaxe — é conseguires explicar cada conceito na defesa, como o
enunciado pede.

---

## 1. Estrutura de um programa Python (Exercício 0)

### `if __name__ == "__main__":`
Quando corres um ficheiro Python diretamente (`python3 ficheiro.py`), o Python
atribui à variável especial `__name__` o valor `"__main__"`. Mas se esse ficheiro
for **importado** por outro (`import ficheiro`), `__name__` passa a ser o nome do
módulo, não `"__main__"`.

**Porque interessa:** isto permite que um ficheiro sirva **dois papéis ao mesmo
tempo**: (1) programa executável e (2) biblioteca reutilizável (módulo) de onde
outros ficheiros podem importar classes/funções sem que o código de teste/demo
corra automaticamente.

```python
def main() -> None:
    print("=== Welcome to My Garden ===")

if __name__ == "__main__":
    main()
```

Se outro ficheiro fizer `from ft_garden_intro import Plant`, o bloco `main()`
**não** é executado — só corre se o ficheiro for o "ponto de entrada" do programa.

### Shebang (`#!`)
Linha `#!/usr/bin/env python3` no topo do ficheiro. Diz ao sistema operativo (Linux/
Unix) **qual interpretador usar** para correr o script diretamente (`./ficheiro.py`
em vez de `python3 ficheiro.py`), desde que o ficheiro tenha permissão de execução
(`chmod +x ficheiro.py`).

---

## 2. Classes e Objetos (Exercício 1)

| Termo | Definição |
|---|---|
| **Classe** | Um "molde"/modelo que define atributos e comportamentos comuns a um grupo de objetos. |
| **Objeto / Instância** | Uma "cópia concreta" criada a partir da classe, com valores próprios. |
| **Atributo** | Uma variável associada a um objeto (ex: `nome`, `altura`). |
| **Método** | Uma função definida dentro de uma classe, que opera sobre os dados do objeto. |
| **Instanciar** | Criar um objeto a partir de uma classe: `p = Plant()`. |

**Porque usar classes em vez de variáveis soltas?** Sem classes, gerir 3 plantas
exigiria 9 variáveis (`nome1, altura1, idade1, nome2, ...`), sem qualquer relação
entre elas. Com uma classe, cada planta é **um objeto autocontido**:

```python
class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height
        self._age = age

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")

rose = Plant("Rose", 25.0, 30)
oak = Plant("Oak", 200.0, 365)
rose.show()  # Rose: 25.0cm, 30 days old
```

---

## 3. Construtor `__init__` (Exercícios 1 e 3)

`__init__` é um **método especial (dunder method)** chamado automaticamente
sempre que se cria (instancia) um objeto. Serve para **inicializar** os atributos.

```python
def __init__(self, name: str, height: float, age: int, growth: float) -> None:
    self._name = name
    self._height = height
    self._age = age
    self._growth = growth
```

### `self`
`self` representa **a instância atual** do objeto — é como o método sabe "de quem"
são os dados que está a manipular. Não é uma palavra reservada, é só uma convenção
(o Python passa a instância automaticamente como primeiro argumento).

```python
rose = Plant("Rose", 25.0, 30, 0.8)
# equivalente conceptualmente a: Plant.__init__(rose, "Rose", 25.0, 30, 0.8)
```

**Exercício 3 (Plant Factory):** o objetivo era garantir que o objeto fica
**pronto a usar logo após a construção** — ou seja, `__init__` já define tudo o
que é preciso, sem passos extra manuais (`p = Plant(...)` e já se pode chamar
`p.grow()`).

---

## 4. Métodos que alteram estado (Exercício 2)

Um objeto não é só dados estáticos — pode ter **comportamento** que muda o seu
próprio estado ao longo do tempo:

```python
def grow(self) -> None:
    self._height += self._growth   # o objeto modifica-se a si próprio

def age(self) -> None:
    self._age += 1
```

Isto é o núcleo do paradigma OO: **os dados e o comportamento que os manipula
vivem juntos**, em vez de teres uma função externa `crescer(planta)` que mexe em
dados de fora.

---

## 5. Encapsulamento (Exercício 4)

**Encapsulamento** = proteger o estado interno de um objeto, obrigando o acesso a
passar por métodos controlados (getters/setters), em vez de deixar qualquer código
alterar os atributos livremente.

### Convenções de nomes em Python

| Convenção | Sintaxe | Significado |
|---|---|---|
| Público | `self.nome` | Qualquer código pode aceder/alterar livremente. |
| **Protegido** (o que o enunciado pede) | `self._nome` | Convenção informal: "não mexer diretamente fora da classe/subclasses", mas o Python **não impede tecnicamente**. |
| Privado (name mangling) | `self.__nome` | Python renomeia internamente para `_Classe__nome`, dificultando (mas não impedindo) o acesso externo. **Não é isto que o enunciado pede.** |

> **Nota importante do enunciado:** pede explicitamente a convenção "protegida"
> (`_nome`, um underscore), **não** o name mangling (`__nome`, dois underscores).

### Validação + getters/setters

```python
def set_height(self, height: float) -> None:
    if height < 0:
        print(f"{self._name}: Error, height can't be negative")
        print("Height update rejected")
    else:
        self._height = height
        print(f"Height updated: {round(self._height, 1)}cm")

def get_height(self) -> float:
    return self._height
```

**Porque interessa:** sem isto, `plant._height = -50` seria sempre possível e
corromperia os dados. Com um setter validado, a classe **garante a sua própria
integridade** — quem usa a classe não precisa de saber as regras de validação,
só confia no método.

---

## 6. Herança (Exercício 5)

**Herança** = uma classe (subclasse/classe filha) reutiliza atributos e métodos
de outra classe (superclasse/classe mãe), podendo adicionar ou modificar
comportamento.

```python
class Flower(Plant):          # Flower "herda de" Plant
    def __init__(self, name, height, age, color, growth) -> None:
        super().__init__(name, height, age, growth)  # chama o __init__ do pai
        self._color = color
        self._bloom = False
```

| Termo | Definição |
|---|---|
| **Superclasse / classe base / classe pai** | `Plant` — a classe geral. |
| **Subclasse / classe derivada / classe filha** | `Flower`, `Tree`, `Vegetable`, `Seed` — classes especializadas. |
| **`super()`** | Dá acesso aos métodos da classe pai a partir da subclasse. Evita duplicar código. |
| **Override (sobrescrita)** | Uma subclasse redefine um método já existente no pai, com comportamento novo (ou estendido). |

### `super()` em `__init__` vs noutros métodos
`super()` pode ser usado em **qualquer método**, não só no construtor:

```python
def show(self) -> None:
    super().show()                       # reutiliza o show() do Plant
    print(f" Color: {self.get_color()}")  # acrescenta o que é próprio de Flower
```

Isto evita **duplicar** o código de `Plant.show()` dentro de `Flower.show()` — é
o princípio **DRY (Don't Repeat Yourself)**.

### Cadeia de herança (inheritance chain)
No exercício 6, `Seed` herda de `Flower`, que por sua vez herda de `Plant`:

```
Plant  →  Flower  →  Seed
```

`Seed.show()` chama `super().show()` (que é `Flower.show()`), que por sua vez
chama `super().show()` (que é `Plant.show()`). Cada nível acrescenta a sua parte:

```python
class Seed(Flower):
    def show(self) -> None:
        super().show()                     # corre Flower.show() → que corre Plant.show()
        print(f" Seeds: {self.get_seeds()}")
```

---

## 7. Polimorfismo (conceito transversal aos ex 5 e 6)

**Polimorfismo** = a capacidade de tratar objetos de classes diferentes (mas
relacionadas por herança) de forma uniforme, cada um respondendo à sua maneira.

```python
plantas = [Flower("Rose", 15.0, 10, "red", 0.8),
           Tree("Oak", 200.0, 365, 5.0, 2.0),
           Seed("Sunflower", 80.0, 45, "yellow", 42, 30.0)]

for p in plantas:
    p.show()   # cada uma imprime de forma diferente, mas todas respondem a show()
```

Não precisas de saber, no `for`, se `p` é uma `Tree` ou uma `Flower` — cada
objeto "sabe" como se mostrar corretamente graças ao *override* de `show()`.

---

## 8. `staticmethod` vs `classmethod` vs método de instância (Exercício 6)

| Tipo | Decorador | Recebe | Uso típico |
|---|---|---|---|
| **Método de instância** | (nenhum) | `self` (a instância) | Comportamento que depende dos dados de **um objeto específico**. Ex: `plant.grow()`. |
| **Método estático** | `@staticmethod` | nada automático | Função relacionada com a classe **conceptualmente**, mas que não precisa de `self` nem de `cls`. Podia ser uma função solta, mas fica "arrumada" dentro da classe. |
| **Método de classe** | `@classmethod` | `cls` (a própria classe) | Usado tipicamente como **fábrica alternativa** de objetos (retorna uma nova instância) ou para aceder/alterar dados partilhados por todas as instâncias. |

```python
class Plant:
    @staticmethod
    def age_checker(age: int) -> bool:
        return age > 365          # não usa self nem cls — é só uma "função utilitária"

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)   # cls == Plant, cria uma instância
```

- `Plant.age_checker(400)` → chama-se **na classe**, sem instanciar nada.
- `Plant.anonymous()` → **cria** uma instância nova sem teres de saber os dados todos.

**Porque `cls` e não `Plant` diretamente?** Se uma subclasse (`Flower`) herdar o
`classmethod`, `cls` torna-se automaticamente `Flower`, e `Flower.anonymous()`
criaria um `Flower`, não um `Plant`. Usar `cls` torna o método **reutilizável por
qualquer subclasse**.

---

## 9. Classes aninhadas (nested classes) e composição (Exercício 6)

Uma **classe aninhada** é definida dentro de outra classe. Não é herança — é
**composição**: `Plant` "tem um" `Stats`, não "é um" `Stats`.

```python
class Plant:
    class Stats:                      # classe aninhada
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def display(self) -> None:
            print(f"Stats: {self._grow_calls} grow, "
                  f"{self._age_calls} age, {self._show_calls} show")

    def __init__(self, name, height, age, growth) -> None:
        ...
        self._stats = self.Stats()    # cada Plant "tem" o seu próprio objeto Stats
```

| Termo | Definição |
|---|---|
| **Composição** ("has-a") | Um objeto contém outro objeto como atributo. Ex: `Plant` tem um `Stats`. |
| **Herança** ("is-a") | Uma classe é um tipo especializado de outra. Ex: `Flower` é um `Plant`. |

**Porque usar uma classe aninhada aqui em vez de meter os contadores direto no
`Plant`?** Porque `Stats` tem uma responsabilidade única e bem definida (contar
chamadas), fica encapsulada, e pode ser **estendida por herança própria** —
exatamente o que acontece com `TreeStats`:

```python
class Tree(Plant):
    class TreeStats(Plant.Stats):     # TreeStats herda de Plant.Stats
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def display(self) -> None:
            super().display()          # reaproveita o display() do Stats
            print(f" {self._shade_calls} shade")
```

Isto combina **os dois conceitos ao mesmo tempo**: `TreeStats` está aninhada
dentro de `Tree` (composição) **e** herda de `Plant.Stats` (herança).

---

## 10. Funções livres vs métodos (Exercício 6)

O enunciado pede uma função **fora de qualquer classe**, que funcione com
qualquer tipo de planta:

```python
def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant.show_stats()
```

Isto funciona com `Flower`, `Tree`, `Seed`, etc. porque todas são (por herança)
um `Plant`, e todas têm `get_name()` e `show_stats()` — outro exemplo de
**polimorfismo**: a função não precisa de saber o tipo exato, só que "é um Plant".

---

## 11. Type hints (transversal a todos os exercícios)

Anotações de tipo indicam que tipo de dados uma função/método espera e devolve.
**Não são impostas em runtime pelo Python** — servem para leitura humana e para
ferramentas como o `mypy` detetarem erros antes de correr o código.

```python
def get_height(self) -> float:
    return self._height

def set_age(self, age: int) -> None:
    ...
```

- `age: int` → o parâmetro `age` deve ser um `int`.
- `-> float` → o método devolve um `float`.
- `-> None` → o método não devolve nada (só tem efeitos secundários, como `print`).
- `-> "Plant"` (com aspas) → *forward reference*: necessário quando o tipo
  referido (`Plant`) ainda não está totalmente definido no momento em que o
  Python lê a anotação (comum em `classmethod`s que devolvem a própria classe).

`mypy ficheiro.py` verifica estas anotações; `flake8 ficheiro.py` verifica o
estilo (PEP 8): comprimento de linha, espaçamento, nomes de variáveis, etc.

---

## 12. Convenções de nomenclatura (PEP 8)

| Elemento | Convenção | Exemplo |
|---|---|---|
| Classe | `PascalCase` | `Plant`, `TreeStats` |
| Função / método / variável | `snake_case` | `get_height`, `trunk_diameter` |
| Atributo protegido | `_snake_case` | `self._height` |

---

## Glossário rápido (para reveres antes da defesa)

- **Classe** — molde para criar objetos.
- **Objeto/Instância** — algo criado a partir de uma classe.
- **Atributo** — dado guardado num objeto.
- **Método** — função pertencente a uma classe.
- **`self`** — referência ao próprio objeto, dentro de um método de instância.
- **`__init__`** — construtor, corre automaticamente ao instanciar.
- **Encapsulamento** — esconder/proteger o estado interno, expor só o necessário.
- **Convenção protegida (`_x`)** — aviso informal de "uso interno", não bloqueado
  pelo Python.
- **Name mangling (`__x`)** — Python renomeia para `_Classe__x`; diferente do
  pedido no enunciado.
- **Herança** — subclasse reutiliza/estende comportamento da superclasse.
- **`super()`** — chama a versão do método na classe pai.
- **Override** — subclasse redefine um método herdado.
- **Polimorfismo** — objetos diferentes respondem de forma própria à mesma
  chamada de método.
- **`staticmethod`** — método sem acesso a `self`/`cls`; função utilitária
  "arrumada" dentro da classe.
- **`classmethod`** — método com acesso a `cls`; útil como construtor
  alternativo (padrão *factory*).
- **Classe aninhada** — classe definida dentro de outra; expressa composição.
- **Composição ("has-a")** — um objeto contém outro como atributo.
- **Herança ("is-a")** — uma classe é um tipo especializado de outra.
- **Type hints** — anotações de tipo, verificadas por `mypy`, não pelo Python
  em runtime.
- **`flake8`** — linter que verifica o estilo do código (PEP 8).
- **DRY (Don't Repeat Yourself)** — princípio de evitar duplicar lógica; motivo
  principal para usar herança + `super()`.

---

## Perguntas típicas de defesa (para treinares a explicar em voz alta)

1. Porque é que `if __name__ == "__main__":` é importante? O que mudaria se
   importasses este ficheiro noutro sem essa proteção?
2. Qual a diferença entre `self._height` e `self.__height`? Qual delas o
   enunciado pede e porquê?
3. Porque é que `Tree.TreeStats` herda de `Plant.Stats` em vez de duplicar os
   três contadores (`grow`, `age`, `show`)?
4. Quando é que usarias `@staticmethod` em vez de `@classmethod`? Dá um exemplo
   de cada, tirado do teu código.
5. Explica a cadeia `Plant → Flower → Seed`: o que acontece exatamente quando
   chamas `seed.show()`?
6. Porque é que `display_stats(plant: Plant)` funciona tanto para um `Tree`
   como para uma `Flower`, sem `if isinstance(...)`?
