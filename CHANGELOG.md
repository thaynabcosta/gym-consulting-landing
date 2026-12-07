# Changelog

Registro das melhorias aplicadas ao projeto, em etapas pequenas.

## [Não publicado]

### Acessibilidade
- `lang` do documento alterado de `en` para `pt-BR`, para que leitores de tela e tradutores automáticos usem a pronúncia e o idioma corretos.
- Botão do menu mobile:
  - corrigido o atributo `arial-label` (erro de digitação, era ignorado pelo navegador) para `aria-label`;
  - adicionados `type="button"`, `aria-expanded` e `aria-controls="nav-links"`;
  - ícone marcado com `aria-hidden="true"` para não ser lido pelo leitor de tela.
- `script.js` passa a atualizar `aria-expanded` e o `aria-label` ("Abrir menu" / "Fechar menu") a cada clique, mantendo o estado sincronizado com o menu visível.

### Correções
- Menu mobile passa a fechar automaticamente ao clicar em um link, evitando que ele fique aberto sobre o conteúdo após a navegação.
- Lógica de abrir/fechar centralizada na função `toggleMenu`, mantendo ícone e atributos ARIA sincronizados em todos os casos.
- Botões "Quero esse plano" agora abrem o WhatsApp com o nome do plano escolhido na mensagem.
- Links externos do WhatsApp padronizados para abrir em nova aba com `rel="noopener noreferrer"`.
- Links "Entrar" e "Cadastre-se" ocultados (comentados no HTML) até a implementação do login, pois apontavam para seções inexistentes.

### Removido
- Seção "Resultados" (depoimentos e antes/depois de exemplo), junto com o link no menu e o arquivo `resultados.css`. A seção continha apenas conteúdo fictício, e a decisão é não exibir depoimentos de clientes.