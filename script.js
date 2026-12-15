const form = document.getElementById('form-cadastro');
const lista = document.getElementById('lista-usuarios');
let usuarios = [];

form.addEventListener('submit', function(event) {
    event.preventDefault();

    const nome = document.getElementById('nome').value;
    const email = document.getElementById('email').value;

    usuarios.push({ id: Date.now(), nome, email });
    form.reset();
    renderizarLista();
});

function removerUsuario(id) {
    usuarios = usuarios.filter(u => u.id !== id);
    renderizarLista();
}

function renderizarLista() {
    lista.innerHTML = '';

    usuarios.forEach(usuario => {
        const li = document.createElement('li');
        li.innerHTML = `
            <span><strong>${usuario.nome}</strong><br><small>${usuario.email}</small></span>
            <button class="btn-remover" onclick="removerUsuario(${usuario.id})">Excluir</button>
        `;
        lista.appendChild(li);
    });
}
