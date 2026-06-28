const sidebar = document.getElementById('deraaSidebar');
const toggle  = document.getElementById('deraaMenuToggle');
const overlay = document.getElementById('deraaOverlay');

function openSidebar() {
    sidebar.classList.add('open');
    overlay.classList.add('open');
}

function closeSidebar() {
    sidebar.classList.remove('open');
    overlay.classList.remove('open');
}

toggle.addEventListener('click', openSidebar);
overlay.addEventListener('click', closeSidebar);
