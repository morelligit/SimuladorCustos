let materiais = [];

// Carregar materiais ao iniciar
document.addEventListener('DOMContentLoaded', function() {
    carregarMateriais();
});

async function carregarMateriais() {
    try {
        const response = await fetch('/materiais');
        materiais = await response.json();
        
        const select = document.getElementById('materialSelect');
        select.innerHTML = '<option value="">Selecione um material</option>';
        
        materiais.forEach(material => {
            const option = document.createElement('option');
            option.value = material.Material;
            option.textContent = ${material.Material} - ;
            select.appendChild(option);
        });
    } catch (error) {
        console.error('Erro ao carregar materiais:', error);
    }
}

function carregarPrecoUnitario() {
    calcularValor();
}

async function calcularValor() {
    const materialSelect = document.getElementById('materialSelect');
    const quantidadeInput = document.getElementById('quantidade');
    const precoUnitarioSpan = document.getElementById('precoUnitario');
    const valorTotalSpan = document.getElementById('valorTotal');
    
    if (!materialSelect.value || !quantidadeInput.value) {
        precoUnitarioSpan.textContent = '-';
        valorTotalSpan.textContent = '-';
        return;
    }
    
    try {
        const response = await fetch('/calcular', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                material: materialSelect.value,
                quantidade: quantidadeInput.value
            })
        });
        
        const data = await response.json();
        precoUnitarioSpan.textContent = 'R$ ' + data.preco_unitario.toLocaleString('pt-BR');
        valorTotalSpan.textContent = 'R$ ' + data.valor_total.toLocaleString('pt-BR');
    } catch (error) {
        console.error('Erro ao calcular:', error);
    }
}

function toggleSidebar() {
    const sidebar = document.getElementById('sidebar');
    const mainContent = document.getElementById('mainContent');
    
    sidebar.classList.toggle('collapsed');
}
