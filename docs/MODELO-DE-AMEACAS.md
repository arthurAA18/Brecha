# Modelo de ameaças do Brecha

Este documento responde a três perguntas: **o que pode dar errado, o que já foi feito a respeito e o que continua em aberto.** Ele cobre o site publicado, o repositório e o CI. Última revisão: 2 de dezembro de 2026.

## 1. O que está sendo protegido

| Ativo | Por que importa |
|---|---|
| Integridade do `index.html` publicado | O visitante precisa receber o que o autor publicou, sem código de terceiros. |
| Privacidade de quem testa | O protótipo não coleta nada, e isso precisa continuar verdadeiro. |
| Conta do autor no GitHub | Quem consegue escrever na `main` controla o que o site publica. |
| Credibilidade do projeto | O link é mostrado em apresentações e a recrutadores. |

O projeto não tem senhas de usuários, banco de dados, chaves de API nem pagamentos. Esses ativos só entram na análise se um dia existirem (seção 5).

## 2. Como as peças se conectam

```mermaid
flowchart LR
    autor["Autor<br/>conta com 2FA"]
    visitante["Visitante<br/>navegador"]
    internet(("Internet<br/>de terceiros"))

    subgraph github["GitHub: fora do meu controle"]
        repo["Repositório<br/>branch main"]
        actions["Actions<br/>testes e checagem da CSP"]
        pages["Pages<br/>serve o index.html"]
    end

    autor -->|"push ou pull request"| repo
    repo -->|"dispara"| actions
    repo -->|"publica"| pages
    pages -->|"HTTPS, um arquivo só"| visitante
    visitante -.->|"bloqueado pela CSP<br/>(connect-src 'none')"| internet
```

Em texto: o autor envia alterações ao repositório; cada alteração dispara os testes e a publicação no GitHub Pages; o visitante recebe um único arquivo por HTTPS, e o navegador bloqueia qualquer conexão de saída que a página tentasse abrir.

Há três fronteiras de confiança: o navegador do visitante (que não confia em nada do que a pessoa digita), o GitHub (um provedor fora do meu controle) e a conta do autor (que decide o que entra na `main`).

## 3. Ameaças e controles

A tabela segue o roteiro STRIDE, de forma simplificada: seis tipos de ameaça (falsificação, adulteração, repúdio, vazamento de informação, negação de serviço e elevação de privilégio), mais uma linha para a cadeia de suprimentos. CSP é a política de segurança de conteúdo, que o navegador aplica ao `index.html`.

| Ameaça | O que foi feito | O que sobra |
|---|---|---|
| **Falsificação.** Um QR code impresso é trocado por outro, ou o site é copiado em outro endereço. | A página original não pede login nem dados, então não há credencial a roubar nela. O endereço oficial está no README.<br>**Verificação:** revisão manual. | Não dá para impedir cópias, porque o código é público. Quem abre confere `arthuraa18.github.io/Brecha` na barra de endereço. Risco aceito. |
| **Adulteração: código injetado.** Um texto digitado nos campos contém HTML ou script (`<img onerror=…>`, `<script>`, `<svg onload=…>`). | Todo texto digitado passa por `esc()` antes de entrar no HTML; os avisos para leitor de tela usam `textContent`; não há `eval`, atributos `on…=` nem script de fora; a CSP só aceita o script cujo hash é conhecido.<br>**Verificação:** `test_texto_digitado_nao_executa_codigo` (3 cargas em 3 lugares: lista, edição e confirmação de exclusão), `test_csp_nao_foi_enfraquecida` e `test_abre_e_funciona_sem_violar_a_csp`. | Baixo: nada é gravado, então o texto só afeta a aba de quem digitou. |
| **Adulteração: arquivo publicado.** Alguém com acesso de escrita (conta comprometida, pull request malicioso aceito) altera o `index.html` ou o CI. | A CSP **não** protege contra isso, porque quem altera o arquivo também atualiza o hash. O que protege é a conta: autenticação em dois fatores, revisão de pull requests e proteção da `main` (exigir pull request e CI verde).<br>**Verificação:** revisão manual das configurações do repositório. | Baixo a médio: o dano seria à credibilidade, não a dados de usuários. A proteção da `main` ainda precisa ser ativada. |
| **Repúdio.** Alguém nega ter feito uma ação. | Não se aplica ao site, que não tem contas nem ações a contestar. No repositório, o histórico do Git registra quem mudou o quê e quando. | Nenhum relevante. |
| **Vazamento: dados do visitante.** A página envia informações a terceiros (requisições, fontes de CDN, analytics, cookies). | A CSP bloqueia qualquer conexão, imagem ou fonte externa (`connect-src 'none'`); a fonte vai embutida no arquivo; a política de referrer é `no-referrer` (por `<meta>`); não há cookies nem armazenamento no aparelho.<br>**Verificação:** `test_nenhuma_requisicao_de_rede` (arquivo e HTTP), `test_nao_guarda_nada_no_aparelho` e `test_html_nao_carrega_nada_de_fora`. | Baixo: o próprio GitHub registra os acessos ao servidor dele, como em qualquer site no GitHub Pages. |
| **Vazamento: segredos.** Uma senha, chave ou token é enviado ao repositório por engano. | O projeto não usa nenhum segredo.<br>**Verificação:** busca por padrões de segredo na revisão de 2 de dezembro de 2026, sem ocorrências. | Baixo. Convém ativar a verificação de segredos nas configurações de segurança do repositório. |
| **Negação de serviço.** O GitHub Pages sai do ar ou limita os acessos. | O protótipo é um arquivo único e funciona offline: dá para baixar o `index.html` e abrir direto no navegador.<br>**Verificação:** `test_abre_e_funciona_sem_violar_a_csp` abre o arquivo por `file://`, sem servidor. | Aceito: a disponibilidade do site depende do GitHub. |
| **Elevação de privilégio.** Um pull request de fora usa o CI para obter permissões ou segredos. | O workflow tem `permissions: contents: read`, usa o gatilho `pull_request` (e não `pull_request_target`) e não usa nenhum segredo.<br>**Verificação:** revisão do `.github/workflows/ci.yml`. | Baixo. |
| **Cadeia de suprimentos.** Uma dependência de teste ou uma ação do GitHub é comprometida. | O site publicado não tem dependência de terceiros. As de teste (pytest e Playwright) têm versão fixa em `tests/requirements.txt` e só rodam no CI; o Dependabot propõe atualizações todo mês.<br>**Verificação:** revisão do `tests/requirements.txt` e do `.github/dependabot.yml`. | Médio a baixo: as ações do GitHub são fixadas por tag, não por hash de commit. Fixar por hash é um passo futuro. |

## 4. Limites da hospedagem

- **Sem cabeçalhos HTTP.** O GitHub Pages não deixa configurá-los, então a CSP vai numa tag `<meta>`. Políticas entregues assim ignoram `frame-ancestors`, `report-uri` e `sandbox`. Na prática, qualquer site pode embutir o protótipo em um `iframe` (como ele não tem ação sensível, o dano seria só visual), e as violações da CSP aparecem apenas no console do navegador, sem relatório automático.
- **`style-src 'unsafe-inline'`.** As telas geram estilos em atributos `style`. CSS não executa código, e as demais diretivas (`default-src 'none'`, `img-src data:`, `font-src data:`) impedem que um estilo carregue qualquer coisa de fora.
- **A publicação não espera os testes.** O Pages publica a `main` a cada alteração, mesmo que o CI falhe. Um commit que quebre o site ou a CSP chega ao ar antes do alerta. A correção planejada é publicar pelo GitHub Actions só depois dos testes (está no roadmap do README).
- **HTTPS.** O GitHub Pages serve o site por HTTPS. Vale conferir em Settings → Pages que a opção **Enforce HTTPS** está marcada.

## 5. Se um dia houver back-end

Este modelo vale para um site estático. Se aparecer servidor, contas ou dados guardados, a análise precisa ser refeita, e estes são os controles mínimos a planejar:

| Quando surgir | Controles mínimos a planejar |
|---|---|
| Servidor próprio | TLS e cabeçalhos de segurança (CSP com `frame-ancestors`, HSTS, `X-Content-Type-Options`, `Referrer-Policy`) configurados no servidor web e conferidos por teste automático. |
| Contas e senhas | Senhas guardadas com hash próprio para isso (Argon2id ou bcrypt), limite de tentativas e cookies de sessão `HttpOnly`, `Secure` e `SameSite`. |
| Dados dos usuários | Coletar o mínimo, avisar na tela, ter base legal e respeitar os direitos do titular, conforme a LGPD (Lei 13.709/2018); definir backup e exclusão. |
| API e banco de dados | Validar toda entrada no servidor, usar consultas parametrizadas, checar autorização em cada recurso, limitar requisições e manter logs sem dados pessoais. |
| Segredos | Fora do repositório (variáveis de ambiente ou cofre), com verificação automática de segredos. |
| Contêiner | Imagem enxuta, processo sem root, varredura de vulnerabilidades da imagem e o mínimo de portas abertas. |

## 6. Quando revisar

Sempre que uma mudança adicionar dado guardado no aparelho, requisição de rede, recurso externo, back-end, dependência nova ou alteração na CSP. Para repetir as verificações automáticas, rode `pytest` (veja o [README](../README.md#como-rodar-os-testes)).
