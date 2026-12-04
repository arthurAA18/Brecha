# Política de segurança

O Brecha é um protótipo acadêmico estático: um único arquivo `index.html`, publicado no GitHub Pages. Não tem servidor próprio, contas, banco de dados nem coleta de dados, e os dados que aparecem na tela são fictícios. Ainda assim, a segurança faz parte do projeto: o que pode dar errado e o que foi feito a respeito está no [modelo de ameaças](docs/MODELO-DE-AMEACAS.md).

## Versões com suporte

Só a versão publicada na branch `main` ([arthuraa18.github.io/Brecha](https://arthuraa18.github.io/Brecha/)) recebe correções.

## O que quero saber

Relate qualquer falha que permita:

- executar código a partir de texto digitado nos campos (XSS);
- fazer a página enviar ou carregar algo de fora, contrariando a política de segurança de conteúdo (CSP);
- enfraquecer a CSP ou os testes que a protegem;
- encontrar uma senha, chave ou token no repositório.

## Como reportar

1. Abra a aba **Security** deste repositório e escolha **Report a vulnerability**. O relato fica privado, entre você e eu.
2. Descreva o problema, os passos para reproduzir, o navegador e a versão e o impacto que você enxerga.
3. Se o botão não aparecer, abra uma issue pedindo um canal privado de contato, **sem detalhes técnicos**.

Por favor, não publique os detalhes antes de eu responder.

## O que esperar

Sou uma pessoa só e estudante, então o prazo é uma meta, não uma garantia: confirmo o recebimento em até 7 dias. Se o relato for válido, corrijo, registro a correção no histórico do repositório e dou o crédito a quem reportou, se a pessoa quiser.

## Fora do escopo

- Ataques que exigem acesso de escrita ao repositório ou à conta do autor no GitHub.
- Cabeçalhos HTTP que o GitHub Pages não deixa configurar (por exemplo, `frame-ancestors`). Esses limites estão descritos no modelo de ameaças.
- Relatórios de scanners automáticos sem prova de impacto.
- Falhas do GitHub Pages ou do navegador em si: reporte aos responsáveis por eles.
