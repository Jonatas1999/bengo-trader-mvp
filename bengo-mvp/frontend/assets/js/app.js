// BenGo Dashboard - Aplicação JavaScript

let ws = null;
let isConnected = false;

// Elementos do DOM
let wsStatusElement, apiStatusElement, lastUpdateElement, tradesTableElement, botStatusElement;

// Função para inicializar elementos DOM
function initializeElements() {
    wsStatusElement = document.getElementById("wsStatus");
    apiStatusElement = document.getElementById("apiStatus");
    lastUpdateElement = document.getElementById("lastUpdate");
    tradesTableElement = document.getElementById("tradesTable");
    botStatusElement = document.getElementById("botStatus");
}

// Função para conectar ao WebSocket
async function connectWebSocket() {
    if (ws && ws.readyState === WebSocket.OPEN) {
        alert("Já conectado!");
        return;
    }
    
    try {
        updateStatus("Conectando...", "warning");
        
        // Conectar ao WebSocket do backend
        ws = new WebSocket("ws://localhost:8000/ws");
        
        ws.onopen = function() {
            console.log("WebSocket conectado");
            isConnected = true;
            updateStatus("Conectado", "success");
            updateWSStatus("Conectado", "success");
        };
        
        ws.onmessage = function(event) {
            console.log("Mensagem recebida:", event.data);
            try {
                const data = JSON.parse(event.data);
                handleWebSocketMessage(data);
            } catch (e) {
                console.log("Mensagem de texto:", event.data);
            }
        };
        
        ws.onerror = function(error) {
            console.error("Erro WebSocket:", error);
            updateStatus("Erro de conexão", "error");
            updateWSStatus("Erro", "error");
        };
        
        ws.onclose = function() {
            console.log("WebSocket desconectado");
            isConnected = false;
            updateStatus("Desconectado", "error");
            updateWSStatus("Desconectado", "error");
        };
        
    } catch (error) {
        console.error("Erro ao conectar:", error);
        updateStatus("Falha na conexão", "error");
    }
}

// Função para desconectar
function disconnectWebSocket() {
    if (ws) {
        ws.close();
        ws = null;
        isConnected = false;
        updateStatus("Desconectado", "error");
        updateWSStatus("Desconectado", "error");
    }
}

// Atualizar status da interface
function updateStatus(message, type) {
    const statusElement = document.querySelector(".status-indicator span");
    const dotElement = document.querySelector(".status-indicator .status-dot");
    
    if (statusElement) {
        statusElement.textContent = message;
    }
    
    if (apiStatusElement) {
        apiStatusElement.textContent = message;
        apiStatusElement.style.color = type === "success" ? "#2ECC71" : 
                                     type === "warning" ? "orange" : "#E74C3C";
    }
    
    if (dotElement) {
        dotElement.style.background = type === "success" ? "#2ECC71" : 
                                    type === "warning" ? "orange" : "#E74C3C";
        dotElement.style.animation = type === "success" ? "pulse 2s infinite" : "none";
    }
    
    if (botStatusElement) {
        const botDot = botStatusElement.querySelector(".status-dot");
        const botText = botStatusElement.querySelector("span");
        
        if (botDot) botDot.style.background = type === "success" ? "#2ECC71" : "#E74C3C";
        if (botText) botText.textContent = message;
    }
    
    // Atualizar timestamp
    const now = new Date();
    lastUpdateElement.textContent = now.toLocaleTimeString();
}

// Atualizar status do WebSocket
function updateWSStatus(message, type) {
    const dot = wsStatusElement.querySelector(".status-dot");
    const text = wsStatusElement.querySelector("span");
    
    dot.style.background = type === "success" ? "#2ECC71" : 
                         type === "warning" ? "orange" : "#E74C3C";
    text.textContent = "WebSocket: " + message;
}

// Manipular mensagens WebSocket
function handleWebSocketMessage(data) {
    if (data.type === "new_trade") {
        addTradeToTable(data.data);
        updateBalance(data.data.profit);
        updateStats();
    }
}

// Adicionar trade à tabela
function addTradeToTable(trade) {
    const row = document.createElement("tr");
    
    // Determinar cor baseado no resultado
    const isWin = trade.status === "WIN";
    const resultColor = isWin ? "#2ECC71" : "#E74C3C";
    const resultText = isWin ? "+$" + trade.profit.toFixed(2) : "-$" + Math.abs(trade.profit).toFixed(2);
    
    row.innerHTML = `
        <td><strong>${trade.pair}</strong></td>
        <td><span style="color: ${trade.direction === "BUY" ? "#2ECC71" : "#E74C3C"};">
            ${trade.direction === "BUY" ? "COMPRA" : "VENDA"}
        </span></td>
        <td>$${trade.entry_price.toFixed(2)}</td>
        <td>$${trade.exit_price.toFixed(2)}</td>
        <td style="color: ${resultColor}; font-weight: 600;">${resultText}</td>
        <td><span class="status-badge" style="background: ${isWin ? "rgba(46, 204, 113, 0.15)" : "rgba(231, 76, 60, 0.15)"}; 
            color: ${resultColor}">${trade.status}</span></td>
    `;
    
    // Adicionar no início da tabela
    if (tradesTableElement.firstChild && tradesTableElement.firstChild.colSpan) {
        tradesTableElement.removeChild(tradesTableElement.firstChild);
    }
    
    tradesTableElement.insertBefore(row, tradesTableElement.firstChild);
    
    // Manter apenas 10 trades
    if (tradesTableElement.children.length > 10) {
        tradesTableElement.removeChild(tradesTableElement.lastChild);
    }
}

// Atualizar saldo (simulação)
function updateBalance(profit) {
    const balanceElement = document.querySelector(".stats-value");
    if (balanceElement) {
        const currentBalance = parseFloat(balanceElement.textContent.replace(/[^0-9.-]+/g, "")) || 0;
        const newBalance = currentBalance + profit;
        balanceElement.textContent = "$ " + newBalance.toFixed(2);
        
        // Atualizar variação percentual
        const changeElement = document.querySelector(".stats-change");
        if (profit > 0) {
            changeElement.innerHTML = '<i class="fas fa-arrow-up"></i> +' + profit.toFixed(2);
            changeElement.className = "stats-change positive";
        }
    }
}

// Atualizar estatísticas
function updateStats() {
    const tradesCount = tradesTableElement.children.length;
    const tradesElement = document.querySelectorAll(".stats-value")[1];
    if (tradesElement && tradesCount > 0) {
        tradesElement.textContent = tradesCount;
    }
}

// Simular um trade (para teste)
function simulateTrade() {
    if (!isConnected) {
        alert("Conecte-se primeiro ao WebSocket!");
        return;
    }
    
    // Enviar requisição para simular trade
    fetch("http://localhost:8000/api/trade", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        }
    })
    .then(response => response.json())
    .then(data => {
        console.log("Trade simulado:", data);
        alert("Trade simulado enviado! Verifique o dashboard.");
    })
    .catch(error => {
        console.error("Erro ao simular trade:", error);
        alert("Erro ao simular trade. Verifique se o backend está rodando.");
    });
}

// Atualizar trades
function refreshTrades() {
    // Para MVP, apenas recarrega os trades da memória
    // Em produção, faria uma requisição à API
    lastUpdateElement.textContent = new Date().toLocaleTimeString();
}

// Inicialização
document.addEventListener("DOMContentLoaded", function() {
    console.log("Dashboard BenGo iniciado");
    
    // Inicializar elementos DOM
    initializeElements();
    
    // Tentar conectar automaticamente após 1 segundo
    setTimeout(function() {
        connectWebSocket();
    }, 1000);
});
