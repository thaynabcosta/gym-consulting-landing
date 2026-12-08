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
- Domínio final definido nas meta tags (`canonical`, `og:url`, `og:image`).
- Número de WhatsApp de exemplo substituído pelo número do cliente em todos os pontos de contato.
- Círculo da Home passa a exibir a foto do treinador (o logo permanece no cabeçalho).

### Adicionado
- `scripts/gerar_imagens.py`: gera favicon, apple-touch-icon e imagem de compartilhamento (Open Graph) a partir do logo. Requer Pillow (`pip install pillow`).
- SEO: `meta description`, `canonical` e `theme-color`.
- Compartilhamento: tags Open Graph e Twitter Card, com imagem de 1200x630 para o preview de links no WhatsApp e nas redes.
- Favicon e `apple-touch-icon`.
- Deploy no Netlify, com publicação automática a cada push na `main`: https://consultoria-fk.netlify.app/

### Removido
- Seção "Resultados" (depoimentos e antes/depois de exemplo), junto com o link no menu e o arquivo `resultados.css`. A seção continha apenas conteúdo fictício, e a decisão é não exibir depoimentos de clientes.
- `src/images/pendente.jfif` (imagem sem uso).

### Pendente
- Trocar `MEU-DOMINIO` pelo domínio real após o deploy (`canonical`, `og:url`, `og:image`).

### Documentação
- README convertido de UTF-16 para UTF-8, corrigindo a exibição de acentos e emojis.
- README atualizado: estrutura de pastas, melhorias pendentes e nova seção de roadmap.
- README: novos previews (desktop e mobile), funcionalidades e tecnologias atualizadas, seções de deploy e roadmap.