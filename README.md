# Landing Page - Consultoria de Treino

🔗 **Acesse:** https://consultoria-fk.netlify.app/

<p align="center">
  <img src="docs/preview-desktop.png" alt="Versão desktop da landing page" width="68%">
  <img src="docs/preview-mobile.png" alt="Versão mobile da landing page" width="24%">
</p>

Landing page desenvolvida para divulgação de uma consultoria de treino personalizada, com foco em apresentar os serviços oferecidos e facilitar o contato com potenciais clientes pelo WhatsApp. Projeto real, em produção, que está evoluindo para um sistema de gerenciamento de consultoria.

> **Status:** 🚧 Em desenvolvimento

---

## ✨ Funcionalidades

- Layout responsivo, mobile first
- Menu mobile acessível (fecha ao clicar em um link, com atributos ARIA)
- Header fixo (sticky navbar) com rolagem suave entre as seções
- Planos com botão direto para o WhatsApp, já com o nome do plano na mensagem
- SEO e compartilhamento: meta tags, Open Graph (preview no WhatsApp) e favicon
- Imagens otimizadas em WebP e carregamento sob demanda
- Deploy automático a cada push na `main` (Netlify)
- Estilos CSS organizados por seção

---

## 🚀 Tecnologias utilizadas

- HTML5, CSS3 e JavaScript (vanilla)
- Google Fonts (Barlow Condensed), Font Awesome e Bootstrap Icons
- Python + Pillow (scripts para gerar e otimizar imagens)
- Netlify (hospedagem e deploy contínuo)

---

## 🚀 Deploy

Publicado no Netlify, com deploy automático a cada push na branch `main`.
Cada Pull Request gera uma prévia do site para conferência antes do merge.

---

## 📁 Estrutura do projeto

```text
.
├── scripts
│   └── gerar_imagens.py
├── src
│   ├── css
│   │   ├── navbar.css
│   │   ├── servicos.css
│   │   ├── sobre.css
│   │   ├── style.css
│   │   └── variables.css
│   ├── images
│   └── js
│       └── script.js
├── CHANGELOG.md
├── index.html
├── .gitignore
└── README.md
```

---

## 📄 Seções da Landing Page

- Home
- Sobre
- Serviços

---

## 🎨 Organização dos estilos

O projeto utiliza uma arquitetura modular para facilitar a manutenção.

| Arquivo | Responsabilidade |
|---------|------------------|
| `variables.css` | Variáveis de cores |
| `navbar.css` | Cabeçalho e menu responsivo |
| `sobre.css` | Seção Sobre |
| `servicos.css` | Cards dos planos |
| `style.css` | Estilos globais e importações |

---

## 📱 Responsividade

A interface foi desenvolvida utilizando **Mobile First**, adaptando-se para diferentes tamanhos de tela através de Media Queries.

---

## 🚧 Melhorias pendentes

- [x] Adicionar links reais para contato
- [x] Melhorar SEO e compartilhamento (meta tags, Open Graph, favicon)
- [x] Corrigir acessibilidade do menu mobile
- [ ] Otimizar performance das imagens e fontes
- [ ] Publicar (deploy)
- [ ] Adicionar animações suaves

---

## ▶️ Como executar

Clone o repositório:

```bash
git clone <https://github.com/thaynabcosta/gym-consulting-landing.git>
```

Acesse a pasta do projeto:

```bash
cd gym-consulting-landing
```

Abra o arquivo `index.html` em qualquer navegador.

---

## 🧭 Roadmap

A landing page é a primeira etapa de um sistema de gerenciamento de consultoria, com perfis de acesso:

- **Admin**: gerencia usuários, planos e assinaturas
- **Consultor**: acompanha seus alunos e cadastra treinos
- **Aluno com plano ativo**: acessa seu treino e acompanhamento
- **Aluno cadastrado (sem plano)**: acesso básico à conta

As melhorias aplicadas em cada etapa estão registradas no [CHANGELOG](./CHANGELOG.md).

## 👩‍💻 Desenvolvedora

Desenvolvido por **Thayná Beatriz**.