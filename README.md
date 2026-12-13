# Estudos de Cinemática com Python

Este repositório reúne dois estudos de cinemática desenvolvidos em Python, utilizando as bibliotecas **NumPy** e **Matplotlib**. Os projetos abordam o lançamento oblíquo e o mecanismo biela-manivela, aplicando conceitos de Física e Engenharia Mecânica por meio de cálculos matemáticos, validações e gráficos.

## Estrutura do projeto

```text
.
├── lancamento_obliquo.py
├── biela_manivela.py
├── requirements.txt
└── README.md
```

## Tecnologias utilizadas

- **Python 3.9+:** desenvolvimento dos programas.
- **NumPy:** cálculos matemáticos e operações numéricas.
- **Matplotlib:** criação e visualização dos gráficos.

Para executar os projetos, instale as dependências e rode os arquivos:

```bash
pip install -r requirements.txt
python lancamento_obliquo.py
python biela_manivela.py
```

Os parâmetros de cada simulação podem ser alterados diretamente nos respectivos arquivos. Os gráficos gerados são salvos em formato PNG.

## 1. Lançamento oblíquo

**Arquivo:** `lancamento_obliquo.py`

O primeiro estudo simula o movimento de um projétil lançado em um determinado ângulo, considerando a ação da gravidade e desconsiderando a resistência do ar.

O programa utiliza as equações da cinemática para determinar a posição horizontal e vertical, além das componentes da velocidade ao longo do tempo.

**Principais cálculos e resultados:**

- Tempo total de voo.
- Altura máxima atingida.
- Alcance horizontal.
- Trajetória do projétil.
- Comparação entre diferentes ângulos de lançamento.

**Exemplo de simulação:**

Condições iniciais: velocidade de 25 m/s e ângulo de lançamento de 45°.

| Grandeza | Resultado |
|---|---:|
| Tempo de voo | 3,60 s |
| Altura máxima | 15,93 m |
| Alcance horizontal | 63,71 m |

O programa também gera gráficos que permitem visualizar a trajetória do projétil e comparar os resultados obtidos com diferentes ângulos de lançamento.

## 2. Mecanismo biela-manivela

**Arquivo:** `biela_manivela.py`

O segundo estudo analisa o comportamento cinemático de um mecanismo biela-manivela, sistema amplamente utilizado em motores de combustão interna e máquinas industriais.

A simulação considera a rotação constante da manivela e calcula o movimento alternativo do pistão, determinando sua posição, velocidade e aceleração durante o ciclo.

**Principais cálculos e validações:**

- Posição do pistão ao longo do movimento.
- Velocidade e aceleração instantâneas.
- Curso total do pistão.
- Análise do comportamento cinemático durante a rotação.
- Comparação entre resultados analíticos e métodos numéricos utilizando NumPy.

**Exemplo de simulação:**

Parâmetros: raio da manivela de 45 mm, comprimento da biela de 150 mm e rotação de 3000 RPM.

| Grandeza | Resultado |
|---|---:|
| Curso do pistão | 90 mm |
| Velocidade máxima | 14,8 m/s |
| Aceleração máxima | 5774 m/s² |

Os resultados são apresentados em gráficos que demonstram a variação da posição, velocidade e aceleração do pistão ao longo do movimento.

## Possibilidades de evolução

Os projetos podem ser ampliados com novas funcionalidades, como a inclusão da resistência do ar no lançamento oblíquo, a criação de animações do mecanismo biela-manivela e o estudo do movimento angular da biela.

## Referências bibliográficas

HIBBELER, R. C. *Dinâmica: Mecânica para Engenharia*.

NORTON, R. L. *Cinemática e Dinâmica dos Mecanismos*.