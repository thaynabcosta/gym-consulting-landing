const mobileBtn = document.querySelector('.btn-mobile')
const navLinks = document.getElementById('nav-links')
const icon = document.querySelector('.btn-mobile i')

mobileBtn.addEventListener('click', () => {
    const isOpen = navLinks.classList.toggle('show')
    icon.classList.toggle('fa-times', isOpen)
    icon.classList.toggle('fa-bars', !isOpen)

    // Mantém o estado do menu acessível para leitores de tela
    mobileBtn.setAttribute('aria-expanded', String(isOpen))
    mobileBtn.setAttribute('aria-label', isOpen ? 'Fechar menu' : 'Abrir menu')
})
