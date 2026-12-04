# QGIS Agente — Repositório de Versões

Este repositório público hospeda exclusivamente os pacotes de distribuição (`.zip` em **Releases**) e o índice `plugins.xml` (no **GitHub Pages**) do plugin **QGIS Agente**, permitindo que o QGIS detecte e instale atualizações automaticamente.

> **Aviso (Beta / Experimental):** o **QGIS Agente** está em fase beta. Os pacotes aqui publicados são para testes e uso com cautela.

## Como adicionar este repositório no QGIS

1. Abra o QGIS e vá em **Complementos → Gerenciar e Instalar Complementos...**
2. Clique na aba **Configurações** (à esquerda).
3. **Obrigatório na fase beta:** marque a opção **Mostrar também os complementos experimentais** (sem ela, o QGIS oculta o plugin e suas atualizações enquanto estiver marcado como `experimental=True`).
4. Em **Repositórios de Complementos**, clique em **Adicionar...**
5. Preencha:
   - **Nome:** `QGIS Agente`
   - **URL:** `https://guedeszx1.github.io/qgis-agente-versoes/plugins.xml`
6. Clique em **OK** e depois em **Recarregar todos os repositórios**.
7. Volte à aba **Todos**, procure por **QGIS Agente** e clique em **Instalar Complemento**.

A partir daí, sempre que uma nova versão for publicada, o próprio QGIS avisará na barra de complementos e permitirá atualizar com um clique.

## Licença

**GPL-2.0-or-later** — veja [LICENSE](LICENSE). O código-fonte completo correspondente a cada versão encontra-se dentro do respectivo arquivo `.zip` nas [Releases](https://github.com/guedeszx1/qgis-agente-versoes/releases).
