// Conversational Chatbot Frontend
(function() {
    const API_URL = 'http://localhost:5000';
    const sessionId = 'chat_' + Date.now();
    
    // DOM Elements
    const chat = document.getElementById('chat');
    const inputForm = document.getElementById('inputForm');
    const userInput = document.getElementById('userInput');
    const loadingIndicator = document.getElementById('loadingIndicator');
    const sendBtn = document.getElementById('sendBtn');
    const clearBtn = document.getElementById('clearBtn');
    const newChatBtn = document.getElementById('newChatBtn');

    function botSay(text) {
        const m = document.createElement('div');
        m.className = 'message bot';
        m.textContent = text;
        chat.appendChild(m);
        chat.scrollTop = chat.scrollHeight;
    }

    function userSay(text) {
        const m = document.createElement('div');
        m.className = 'message user';
        m.textContent = text;
        chat.appendChild(m);
        chat.scrollTop = chat.scrollHeight;
    }

    function setLoading(isLoading) {
        loadingIndicator.classList.toggle('hidden', !isLoading);
        sendBtn.disabled = isLoading;
        userInput.disabled = isLoading;
    }

    async function startChat() {
        setLoading(true);
        try {
            const response = await fetch(`${API_URL}/api/start`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ sessionId })
            });

            if (!response.ok) throw new Error(`HTTP ${response.status}`);
            const data = await response.json();
            
            if (data.error) {
                botSay(`Error: ${data.error}`);
            } else {
                botSay(data.message);
            }
        } catch (err) {
            botSay(`Connection error: ${err.message}`);
        } finally {
            setLoading(false);
        }
    }

    async function sendMessage(text) {
        userSay(text);
        userInput.value = '';
        setLoading(true);

        try {
            const response = await fetch(`${API_URL}/api/chat`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    sessionId,
                    message: text
                })
            });

            if (!response.ok) {
                const errData = await response.json();
                if (errData.hint) {
                    botSay(`⚠️ ${errData.error}\n\n${errData.hint}`);
                } else {
                    botSay(`Error: ${errData.error}`);
                }
                return;
            }

            const data = await response.json();
            if (data.error) {
                botSay(`Error: ${data.error}`);
            } else {
                botSay(data.message);
            }
        } catch (err) {
            botSay(`Network error: ${err.message}`);
        } finally {
            setLoading(false);
        }
    }

    // Event Listeners
    inputForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const v = userInput.value.trim();
        if (!v || sendBtn.disabled) return;
        sendMessage(v);
    });

    clearBtn.addEventListener('click', async () => {
        try {
            await fetch(`${API_URL}/api/clear`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ sessionId })
            });
            chat.innerHTML = '';
            botSay('Chat cleared. What would you like to talk about?');
        } catch (err) {
            botSay(`Error clearing chat: ${err.message}`);
        }
    });

    newChatBtn.addEventListener('click', () => {
        chat.innerHTML = '';
        startChat();
    });

    // Initialize
    startChat();
})();
