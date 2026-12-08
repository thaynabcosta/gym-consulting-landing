# Landing Page - Consultoria de Treino

🔗 **Acesse:** https://consultoria-fk.netlify.app/

![Preview da Landing Page](./home-page.png)

Landing page desenvolvida para divulgação de uma consultoria de treino personalizada, com foco em apresentar os serviços oferecidos, gerar credibilidade através de resultados reais e facilitar o contato com potenciais clientes.

> **Status:** 🚧 Em desenvolvimento

---

## ✨ Funcionalidades

- Layout responsivo
- Menu de navegação para dispositivos móveis
- Header fixo (Sticky Navbar)
- Seção inicial (Hero)
- Seção "Sobre"
- Seção de serviços
- Componentes reutilizáveis
- Organização modular dos estilos CSS

---

## 🚀 Tecnologias utilizadas

- HTML5
- CSS3
- JavaScript (Vanilla JS)
- Google Fonts
- Font Awesome
- Bootstrap Icons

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