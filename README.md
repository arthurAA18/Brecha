<p align="center">
  <img src="imagens/banner.png" alt="Brecha, aplicativo para estudar no tempo livre de agora. Ao lado do nome, duas telas do protótipo: a Tela Inicial com 15 minutos escolhidos e a Tela de Progresso com 5 de 12 blocos concluídos." width="100%">
</p>

<p align="center">
  <a href="https://arthuraa18.github.io/Brecha/"><img alt="Protótipo de alta fidelidade" src="https://img.shields.io/badge/prot%C3%B3tipo-alta%20fidelidade-2457C5?style=flat-square"></a>
  <a href="https://github.com/arthurAA18/Brecha/actions/workflows/ci.yml"><img alt="Estado da integração contínua" src="https://github.com/arthurAA18/Brecha/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Disciplina Design de UX/UI" src="https://img.shields.io/badge/disciplina-Design%20de%20UX%2FUI-15233B?style=flat-square">
  <img alt="Contraste no nível AA das WCAG" src="https://img.shields.io/badge/contraste-WCAG%20AA-17784A?style=flat-square">
  <img alt="Feito com HTML, CSS e JavaScript, sem bibliotecas" src="https://img.shields.io/badge/feito%20com-HTML%20%C2%B7%20CSS%20%C2%B7%20JS-B5510B?style=flat-square">
</p>

> **Em uma frase:** projeto acadêmico de UX/UI (Unidades 3 a 5), entregue como protótipo clicável de alta fidelidade e publicado no GitHub Pages. Além do design, o repositório documenta a parte técnica: política de segurança de conteúdo (CSP), testes automáticos, integração contínua, política de segurança e modelo de ameaças.

## Teste agora

<table>
  <tr>
    <td valign="middle">
      <p><b>No celular:</b> aponte a câmera para o QR code. O aplicativo abre com a logo do Brecha e ocupa a tela inteira, como um app de verdade.</p>
      <p><b>No computador:</b> abra o link abaixo. O celular aparece no centro da tela, e o botão <i>Guia do protótipo</i>, no canto superior direito, mostra o roteiro.</p>
      <p><a href="https://arthuraa18.github.io/Brecha/"><b>▶ Abrir o protótipo</b></a></p>
    </td>
    <td align="center" valign="middle" width="220">
      <img src="imagens/qr-code.png" alt="QR code que abre o protótipo do Brecha no celular" width="200">
    </td>
  </tr>
</table>

> Os dados do protótipo são fictícios. Nada é enviado nem guardado no aparelho: ao recarregar a página, tudo volta ao início.

## O que este repositório mostra

| Área | O que você encontra aqui |
|---|---|
| **Cibersegurança** | Política de segurança de conteúdo (CSP) com hash, testes que tentam injetar código pelos campos do app, [modelo de ameaças](docs/MODELO-DE-AMEACAS.md) e [política de segurança](SECURITY.md). |
| **Infraestrutura** | Integração contínua com GitHub Actions, atualização automática de dependências (Dependabot), hospedagem estática no GitHub Pages e o plano de uma versão com back-end em contêiner (veja o [roadmap](#roadmap)). |
| **Redes** | Testes que registram toda requisição de rede da página para provar que nenhuma sai do arquivo e, em outro repositório, o laboratório [Andrade Tech Solutions](https://github.com/arthurAA18/andrade-tech-solutions). |
| **Suporte técnico** | Passo a passo para rodar e alterar o projeto e uma mensagem de falha que diz exatamente qual comando corrige o problema. |

## Sobre o projeto

O **Brecha** ajuda quem concilia trabalho e faculdade a estudar nos pequenos intervalos do dia. Em vez de uma lista enorme de tarefas, o aplicativo faz uma única pergunta: **quanto tempo você tem agora?** Com a resposta (5, 15 ou 30 minutos), sugere um bloco de estudo que cabe nesse tempo.

O projeto foi pensado para a **Camila Ferreira**, uma persona criada para a disciplina (fictícia), e reúne as etapas da Unidade 3 à Unidade 5 de Design de UX/UI: do briefing até o protótipo de alta fidelidade.

**Autor:** Arthur Andrade, estudante de Tecnólogo em Sistemas de Informação, com foco em suporte técnico, redes, infraestrutura e cibersegurança. Meu projeto principal de redes é o [Andrade Tech Solutions](https://github.com/arthurAA18/andrade-tech-solutions).

## As telas

<table>
  <tr>
    <td align="center" width="25%"><img src="imagens/tela-inicial.png" alt="Tela Inicial: pergunta Quanto tempo você tem agora, três opções de tempo, cartão com o bloco sugerido e os botões Concluir bloco e Trocar sugestão" width="200"></td>
    <td align="center" width="25%"><img src="imagens/tela-conteudo.png" alt="Cadastro de Conteúdo, lista Meu conteúdo: botão Adicionar matéria e blocos agrupados por matéria" width="200"></td>
    <td align="center" width="25%"><img src="imagens/tela-formulario.png" alt="Cadastro de Conteúdo, formulário Nova matéria com os campos nome, título, duração e categoria e o botão Salvar bloco" width="200"></td>
    <td align="center" width="25%"><img src="imagens/tela-progresso.png" alt="Tela de Progresso: aviso Bloco concluído, 5 de 12 com barra de progresso e a mensagem Bom ritmo" width="200"></td>
  </tr>
  <tr>
    <td align="center" valign="top"><b>Tela Inicial</b><br><sub>Responde à pergunta "o que estudar agora?" com um bloco que cabe no tempo escolhido.</sub></td>
    <td align="center" valign="top"><b>Cadastro de Conteúdo</b><br><sub>Onde se guarda o que se quer estudar, em blocos de 5, 15 ou 30 minutos, por matéria.</sub></td>
    <td align="center" valign="top"><b>Nova matéria</b><br><sub>Quatro campos para cadastrar um bloco, com erros explicados em texto.</sub></td>
    <td align="center" valign="top"><b>Tela de Progresso</b><br><sub>Mostra a semana de forma leve, sem cobrança: número, barra e mensagem de incentivo.</sub></td>
  </tr>
</table>

### Roteiro de 2 minutos

1. **Tela Inicial:** toque em **15 min** e veja o bloco sugerido.
2. **Tela de Progresso:** toque em **Concluir bloco** e veja a semana (5 de 12).
3. **Cadastro de Conteúdo:** em **Conteúdo**, toque em **Adicionar matéria**, preencha os campos e salve um bloco.

No computador, o *Guia do protótipo* também tem atalhos para cada estado das telas (primeiro uso, nenhum bloco cabe, confirmar exclusão, semana vazia) e o botão **Reiniciar protótipo**.

## Engenharia e segurança

O protótipo é um arquivo único, sem bibliotecas. Cada controle abaixo é conferido automaticamente a cada alteração, e o resultado aparece no selo de status no topo desta página.

| Controle | Como funciona | Como é verificado |
|---|---|---|
| Sem dependências de fora | HTML, CSS e JavaScript no mesmo arquivo; a fonte vai embutida, sem CDN | `test_html_nao_carrega_nada_de_fora` |
| Sem rede | A política de segurança bloqueia qualquer conexão (`connect-src 'none'`) e o protótipo não faz nenhuma requisição além do próprio arquivo | `test_nenhuma_requisicao_de_rede` |
| Política de segurança de conteúdo (CSP) | O script só executa se o hash SHA-256 dele estiver na política; sem `unsafe-inline` nem `unsafe-eval` em scripts | `tools/csp.py --check`, `test_csp_nao_foi_enfraquecida`, `test_abre_e_funciona_sem_violar_a_csp` |
| Texto digitado não vira código | O que a pessoa escreve nos campos é escapado na lista, no formulário de edição e na confirmação de exclusão | `test_texto_digitado_nao_executa_codigo` (três cargas de XSS) |
| Nada fica no aparelho | Sem cookies, `localStorage`, `sessionStorage`, IndexedDB nem cache | `test_nao_guarda_nada_no_aparelho` |
| Acessibilidade medida | Contraste mínimo de 4,5 para 1, alvos de toque de 44 × 44 px em todos os estados, foco visível no teclado, animação desligada em "reduzir movimento", sem rolagem horizontal de 320 a 414 px | `test_contraste_minimo_aa_da_paleta`, `test_alvos_de_toque_de_pelo_menos_44px` e outros |
| Integração contínua | O GitHub Actions roda a checagem da CSP e os testes (36, na última revisão) a cada alteração e em cada pull request | Selo de status no topo e aba **Actions**; configuração em [`ci.yml`](.github/workflows/ci.yml) |

Documentos de apoio: [SECURITY.md](SECURITY.md) (como reportar uma falha) e [docs/MODELO-DE-AMEACAS.md](docs/MODELO-DE-AMEACAS.md) (o que pode dar errado, o que foi feito e o que sobra de risco).

### Limites assumidos

- O GitHub Pages não permite configurar cabeçalhos HTTP. Por isso a CSP vai numa tag `<meta>`, que não suporta `frame-ancestors`. Em um servidor próprio, a política passaria para os cabeçalhos.
- `style-src` mantém `'unsafe-inline'`, porque as telas geram estilos em atributos. Estilo não executa código, e a política já bloqueia qualquer conexão e imagem externa.
- **A publicação não espera os testes.** O GitHub Pages publica a `main` a cada alteração, mesmo que o CI falhe. Por isso o roadmap inclui publicar pelo GitHub Actions só depois que os testes passarem.
- A CSP protege contra código injetado por entrada de usuário ou por terceiros. Ela não protege contra quem tem acesso de escrita ao repositório, e por isso o modelo de ameaças recomenda autenticação em dois fatores e proteção da branch `main`.
- O CI usa as ações oficiais do GitHub por tag de versão, com atualização mensal pelo Dependabot. Fixar por hash de commit é um passo futuro.

### Como rodar os testes

Precisa de Python 3.10 ou mais novo.

```bash
pip install -r tests/requirements.txt
python -m playwright install chromium
python tools/csp.py --check
pytest
```

### Como alterar o protótipo

Texto, estilos e telas podem ser editados à vontade. **Se mexer dentro da tag `<script>`**, o hash dela muda e o navegador passa a recusar o script (a tela fica em branco). Depois de editar, rode:

```bash
python tools/csp.py --write
pytest
```

O primeiro comando recalcula o hash e regrava a política no `index.html`; o segundo confirma que nada quebrou.

## Decisões de design

### Identidade visual

Uma cor para cada duração, sempre acompanhada de ícone e texto. O resto da tela é neutro: nas três versões da Tela Inicial, cerca de 67% é fundo e branco, 11% é tinta e 20% é a cor da duração.

<p align="center">
  <img src="imagens/paleta.png" alt="Paleta do Brecha: verde 17784A para 5 minutos e confirmação, azul 2457C5 para 15 minutos, laranja B5510B para 30 minutos, vermelho B42318 para erro e Apagar, tinta 15233B para texto e botões, fundo F2F5FA para o fundo das telas" width="100%">
</p>

| Cor | Código | Uso | Sentido pretendido |
|---|---|---|---|
| Verde | `#17784A` | 5 min e confirmação | crescimento e calma |
| Azul | `#2457C5` | 15 min | confiança e equilíbrio |
| Laranja | `#B5510B` | 30 min | energia e estímulo |
| Perigo | `#B42318` | erro e Apagar | alerta |
| Tinta | `#15233B` | texto e botões | seriedade e credibilidade |
| Fundo | `#F2F5FA` | fundo das telas | leveza e paz |

Os significados das cores variam com a cultura (HELLER, 2013). O vermelho só aparece em *Apagar* e nos erros; a Tela de Progresso não usa alerta, para manter um tom de apoio e não de pressão.

**Tipografia:** [Atkinson Hyperlegible Next](https://github.com/googlefonts/atkinson-hyperlegible-next), criada para distinguir bem caracteres parecidos como `0 O 1 I l`.

### Leis da Gestalt na prática

| Princípio | Onde aparece |
|---|---|
| Proximidade | As opções de tempo ficam juntas e afastadas do cartão; cada rótulo fica colado ao seu campo. |
| Semelhança | As opções têm o mesmo formato e a escolhida ganha a cor da duração; o botão secundário tem o formato do principal, mas claro. |
| Figura e fundo | O botão escuro da ação principal se destaca do fundo claro. |
| Região comum | O cartão colorido reúne tudo o que pertence ao bloco; o contorno do aviso reúne ícone e texto. |
| Continuidade | A barra de progresso leva o olhar até o fim do trilho. |
| Fechamento | O anel aberto do logotipo é lido como um círculo completo. |
| Pregnância ("boa forma") | Uma coluna, margens iguais e poucas cores: com a tela desfocada, a ordem continua visível. |

### Acessibilidade

- **Daltonismo:** a duração nunca depende só da cor; sempre há ícone e texto.
- **Contraste mínimo de 4,5 : 1** (WCAG 1.4.3). As combinações de texto do app passam no nível AA (os controles desativados, que a WCAG dispensa de contraste, ficam mais claros de propósito):

| Combinação | Contraste |
|---|---|
| Tinta sobre fundo | 14,4 : 1 |
| Texto de apoio sobre fundo | 5,3 : 1 |
| Branco sobre verde | 5,5 : 1 |
| Branco sobre azul | 6,5 : 1 |
| Branco sobre laranja | 5,1 : 1 |
| Vermelho de erro sobre fundo | 6,0 : 1 |

- **Alvos de toque:** todos os controles têm pelo menos 44 × 44 px e usam só toques simples.
- **Teclado e leitor de tela:** foco visível, nomes nos campos e avisos falados das mudanças.
- **Movimento:** a animação de abertura respeita a opção "reduzir movimento" do sistema.

## Do briefing ao protótipo

- [x] Briefing
- [x] Pesquisa
- [x] Síntese e persona
- [x] Ideação
- [x] Arquitetura da informação
- [x] Wireframes
- [x] Protótipo de alta fidelidade
- [ ] Teste de usabilidade, com 3 a 5 estudantes, usando as três tarefas do roteiro acima

O estudo em grupo ficou de fora do escopo e é uma possibilidade para uma fase futura.

## Roadmap

O que já foi feito e o que vem depois, em ordem de prioridade:

- [x] Protótipo de alta fidelidade com as três telas
- [x] Testes automáticos, integração contínua e política de segurança de conteúdo
- [x] Política de segurança (`SECURITY.md`) e modelo de ameaças
- [ ] Aplicar o teste de usabilidade e publicar os achados (problemas, severidade e o que mudou)
- [ ] Publicar pelo GitHub Actions só quando os testes passarem
- [ ] Instalar na tela inicial e funcionar sem internet (PWA)
- [ ] Guardar os blocos no aparelho, com aviso de privacidade e teste de que nada sai dele
- [ ] Versão com back-end em contêiner, atrás de um servidor web com TLS e cabeçalhos de segurança, usando o modelo de ameaças como lista de controles

## Veja também

**[Andrade Tech Solutions](https://github.com/arthurAA18/andrade-tech-solutions):** simulação de rede empresarial no Cisco Packet Tracer, com VLANs, roteamento entre VLANs, DHCP/DNS/HTTP, SSH, ACLs, NAT/PAT, Port Security, EtherChannel/RSTP e Syslog/NTP, documentada com topologia, endereçamento VLSM, configurações e testes. É o meu projeto principal de redes.

## Como rodar no seu computador

Não precisa instalar nada nem de internet: baixe o arquivo [`index.html`](index.html) e abra no navegador.

O protótipo é um único arquivo, com HTML, CSS e JavaScript puros, sem bibliotecas, sem requisições de rede e com a fonte já incorporada.

## Estrutura do repositório

```text
Brecha/
├── index.html                  # o protótipo (arquivo único, funciona offline)
├── README.md                   # esta página
├── SECURITY.md                 # como reportar uma falha
├── pytest.ini
├── .gitignore
├── .github/
│   ├── workflows/ci.yml        # testes e checagem da CSP a cada alteração
│   └── dependabot.yml          # atualização das ações e das dependências de teste
├── docs/
│   └── MODELO-DE-AMEACAS.md    # ameaças, controles e riscos que sobram
├── tests/                      # testes automáticos (Playwright + pytest)
├── tools/csp.py                # calcula e confere a política de segurança
└── imagens/                    # banner, telas, paleta, QR code e logotipo
```

## Créditos e licenças

- **Autor:** Arthur Andrade ([@arthurAA18](https://github.com/arthurAA18)), do Tecnólogo em Sistemas de Informação, Centro Universitário Uni São José. Projeto acadêmico da disciplina de Design de UX/UI, 2026.
- **Código e imagens:** todos os direitos reservados ao autor.
- **Fonte:** Atkinson Hyperlegible Next, © 2020–2024 The Atkinson Hyperlegible Next Project Authors, sob a [SIL Open Font License 1.1](https://openfontlicense.org).

## Referências

FARINA, Modesto; PEREZ, Clotilde; BASTOS, Dorinho. **Psicodinâmica das cores em comunicação**. 6. ed. São Paulo: Blucher, 2011.

GOMES FILHO, João. **Gestalt do objeto**: sistema de leitura visual da forma. São Paulo: Escrituras, 2000.

HELLER, Eva. **A psicologia das cores**: como as cores afetam a emoção e a razão. São Paulo: Gustavo Gili, 2013.

MACHADO, Gustavo M.; OLIVEIRA, Manuel M.; FERNANDES, Leandro A. F. A physiologically-based model for simulation of color vision deficiency. **IEEE Transactions on Visualization and Computer Graphics**, v. 15, n. 6, p. 1291-1298, 2009.

W3C. **Web Content Accessibility Guidelines (WCAG) 2.1**. [S. l.]: W3C, 2018. Disponível em: https://www.w3.org/TR/WCAG21/.
