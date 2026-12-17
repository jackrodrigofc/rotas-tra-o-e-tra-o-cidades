# Rotas & Cidades — fork experimental do OpenTTD

Projeto independente para evoluir o **OpenTTD 15.3** em um simulador de transportes, cidades e cadeias industriais.

**Estado atual:** primeira alteração de identificação na janela do menu. Ainda **não** implementamos gasolina, postos de combustível, novas indústrias ou interface própria. O executável será gerado pelo GitHub Actions, não está incluído no repositório.

## Como baixar o jogo compilado

1. Abra a aba **Actions** deste repositório.
2. Selecione **Rotas & Cidades - Windows x64** e clique em **Run workflow** (ou use a execução iniciada automaticamente pelo commit).
3. Aguarde o resultado. Se ficar verde, abra a execução e, em **Artifacts**, baixe **Rotas-e-Cidades-Windows-x64**.
4. Extraia o ZIP e execute \`openttd.exe\`. Pode ser necessário instalar os gráficos livres pelo gerenciador de conteúdo do próprio OpenTTD.

## Como funciona a compilação

O arquivo \`.github/workflows/windows-build.yml\` obtém [OpenTTD 15.3](https://github.com/OpenTTD/OpenTTD/tree/15.3), executa \`tools/patch_intro.py\`, instala dependências via vcpkg e compila em uma máquina virtual Windows no GitHub.

A primeira execução pode falhar por versões de dependências ou configuração do compilador. Nesse caso, o log da aba Actions indica a etapa a corrigir.

## Próximas funcionalidades

- Novas cargas, refinaria produzindo gasolina e diesel e postos de combustível.
- Extensão de veículos e cadeias logísticas, mantendo sinais, estações e demais sistemas do motor original.
- Identidade gráfica própria e atualização da experiência de gerenciamento.

## Licenças e créditos

Projeto derivado de [OpenTTD](https://github.com/OpenTTD/OpenTTD), licenciado sob **GNU GPL v2**. Preserve créditos, avisos de autoria e licenças. Gráficos, sons e músicas possuem licenças específicas. Para redistribuir binários modificados, disponibilize também o código-fonte correspondente e as informações de licença exigidas. O arquivo de personalização e esta automação estão neste repositório; o código-fonte base é a tag 15.3 do OpenTTD. Este projeto não é oficial nem afiliado à equipe OpenTTD.

Documentação: [OpenTTD — compiling](https://github.com/OpenTTD/OpenTTD/blob/15.3/COMPILING.md) · [GitHub Actions](https://docs.github.com/en/actions).
