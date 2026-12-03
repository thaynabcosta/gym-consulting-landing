const mobileBtn = document.querySelector('.btn-mobile')
const navLinks = document.getElementById('nav-links')
const icon = mobileBtn.querySelector('i')

// force: true = abre, false = fecha, undefined = alterna
function toggleMenu(force) {
    const isOpen = navLinks.classList.toggle('show', force)
    icon.classList.toggle('fa-times', isOpen)
    icon.classList.toggle('fa-bars', !isOpen)

    // Mantém o estado do menu acessível para leitores de tela
    mobileBtn.setAttribute('aria-expanded', String(isOpen))
    mobileBtn.setAttribute('aria-label', isOpen ? 'Fechar menu' : 'Abrir menu')
}

mobileBtn.addEventListener('click', () => toggleMenu())

// Fecha o menu ao clicar em qualquer link
navLinks.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => toggleMenu(false))
})