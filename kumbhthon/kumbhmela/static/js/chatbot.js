// Kumbh Mela Chatbot
class KumbhMelaChatbot {
    constructor() {
        this.isOpen = false;
        this.messages = [];
        this.isListening = false;
        this.recognition = null;
        this.synthesis = window.speechSynthesis;
        this.init();
    }

    init() {
        this.createChatbotHTML();
        this.initSpeechRecognition();
        this.setupEventListeners();
        this.addWelcomeMessage();
    }

    initSpeechRecognition() {
        // Check if browser supports speech recognition
        const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
        
        if (SpeechRecognition) {
            this.recognition = new SpeechRecognition();
            this.recognition.continuous = false;
            this.recognition.interimResults = false;
            this.recognition.lang = 'en-US';

            this.recognition.onstart = () => {
                this.isListening = true;
                this.updateVoiceButton();
                this.showListeningIndicator();
            };

            this.recognition.onresult = (event) => {
                const transcript = event.results[0][0].transcript;
                document.getElementById('chatbot-input').value = transcript;
                this.isListening = false;
                this.updateVoiceButton();
                this.hideListeningIndicator();
                // Auto-send the message after voice input
                setTimeout(() => this.sendMessage(), 500);
            };

            this.recognition.onerror = (event) => {
                console.error('Speech recognition error:', event.error);
                this.isListening = false;
                this.updateVoiceButton();
                this.hideListeningIndicator();
                
                let errorMsg = 'Sorry, I couldn\'t hear you. Please try again.';
                if (event.error === 'no-speech') {
                    errorMsg = 'No speech detected. Please try again.';
                } else if (event.error === 'not-allowed') {
                    errorMsg = 'Microphone permission denied. Please enable microphone access.';
                }
                
                this.addMessage({
                    text: errorMsg,
                    sender: 'bot',
                    timestamp: new Date()
                });
            };

            this.recognition.onend = () => {
                this.isListening = false;
                this.updateVoiceButton();
                this.hideListeningIndicator();
            };
        } else {
            console.warn('Speech recognition not supported in this browser');
        }
    }

    createChatbotHTML() {
        const chatbotHTML = `
            <div id="chatbot-container" class="chatbot-container">
                <div id="chatbot-window" class="chatbot-window">
                    <div class="chatbot-header">
                        <div class="chatbot-header-content">
                            <div class="chatbot-avatar">🤖</div>
                            <div>
                                <h3 class="chatbot-title">Kumbh Mela Assistant</h3>
                                <p class="chatbot-subtitle">How can I help you today?</p>
                            </div>
                        </div>
                        <button id="chatbot-close" class="chatbot-close-btn">×</button>
                    </div>
                    <div id="chatbot-messages" class="chatbot-messages"></div>
                    <div class="chatbot-input-area">
                        <div class="quick-actions">
                            <button class="quick-btn" data-action="registration">Registration</button>
                            <button class="quick-btn" data-action="packages">Packages</button>
                            <button class="quick-btn" data-action="parking">Parking</button>
                            <button class="quick-btn" data-action="hotel">Hotels</button>
                        </div>
                        <div class="input-wrapper">
                            <button id="chatbot-voice" class="chatbot-voice-btn" title="Click to speak">
                                <span class="voice-icon">🎤</span>
                            </button>
                            <input type="text" id="chatbot-input" class="chatbot-input" placeholder="Type your message or click mic to speak...">
                            <button id="chatbot-send" class="chatbot-send-btn">
                                <span>➤</span>
                            </button>
                        </div>
                        <div id="listening-indicator" class="listening-indicator">
                            <span class="listening-text">🎤 Listening...</span>
                            <div class="listening-animation"></div>
                        </div>
                    </div>
                </div>
                <button id="chatbot-toggle" class="chatbot-toggle-btn">
                    <span class="chatbot-icon">💬</span>
        <span class="chatbot-badge">1</span>
                </button>
            </div>
        `;
        document.body.insertAdjacentHTML('beforeend', chatbotHTML);
    }

    setupEventListeners() {
        const toggleBtn = document.getElementById('chatbot-toggle');
        const closeBtn = document.getElementById('chatbot-close');
        const sendBtn = document.getElementById('chatbot-send');
        const voiceBtn = document.getElementById('chatbot-voice');
        const input = document.getElementById('chatbot-input');
        const quickBtns = document.querySelectorAll('.quick-btn');

        toggleBtn.addEventListener('click', () => this.toggleChatbot());
        closeBtn.addEventListener('click', () => this.closeChatbot());
        sendBtn.addEventListener('click', () => this.sendMessage());
        
        if (voiceBtn) {
            voiceBtn.addEventListener('click', () => this.toggleVoiceInput());
        }
        
        input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.sendMessage();
            }
        });

        quickBtns.forEach(btn => {
            btn.addEventListener('click', (e) => {
                const action = e.target.getAttribute('data-action');
                this.handleQuickAction(action);
            });
        });
    }

    toggleVoiceInput() {
        if (!this.recognition) {
            this.addMessage({
                text: 'Sorry, voice input is not supported in your browser. Please use Chrome, Edge, or Safari for voice features.',
                sender: 'bot',
                timestamp: new Date()
            });
            return;
        }

        if (this.isListening) {
            this.recognition.stop();
            this.isListening = false;
            this.updateVoiceButton();
            this.hideListeningIndicator();
        } else {
            try {
                this.recognition.start();
            } catch (error) {
                console.error('Error starting recognition:', error);
                this.addMessage({
                    text: 'Please allow microphone access to use voice input.',
                    sender: 'bot',
                    timestamp: new Date()
                });
            }
        }
    }

    updateVoiceButton() {
        const voiceBtn = document.getElementById('chatbot-voice');
        if (voiceBtn) {
            if (this.isListening) {
                voiceBtn.classList.add('listening');
                voiceBtn.title = 'Click to stop listening';
            } else {
                voiceBtn.classList.remove('listening');
                voiceBtn.title = 'Click to speak';
            }
        }
    }

    showListeningIndicator() {
        const indicator = document.getElementById('listening-indicator');
        if (indicator) {
            indicator.classList.add('active');
        }
    }

    hideListeningIndicator() {
        const indicator = document.getElementById('listening-indicator');
        if (indicator) {
            indicator.classList.remove('active');
        }
    }

    toggleChatbot() {
        this.isOpen = !this.isOpen;
        const window = document.getElementById('chatbot-window');
        const toggle = document.getElementById('chatbot-toggle');
        
        if (this.isOpen) {
            window.classList.add('open');
            toggle.classList.add('hidden');
            document.getElementById('chatbot-input').focus();
        } else {
            window.classList.remove('open');
            toggle.classList.remove('hidden');
        }
    }

    closeChatbot() {
        this.isOpen = false;
        document.getElementById('chatbot-window').classList.remove('open');
        document.getElementById('chatbot-toggle').classList.remove('hidden');
    }

    addWelcomeMessage() {
        const voiceSupport = this.recognition ? "\n\n🎤 You can also speak to me! Click the microphone button to use voice input." : "";
        const welcomeMessage = {
            text: "Namaste! 🙏 Welcome to Kumbh Mela 2026. I'm here to help you with:\n\n• Customer Registration\n• Package Bookings\n• Parking Services\n• Hotel Accommodation\n• Agent Information\n• Business Registration" + voiceSupport + "\n\nHow can I assist you today?",
            sender: 'bot',
            timestamp: new Date()
        };
        this.addMessage(welcomeMessage);
    }

    addMessage(message) {
        this.messages.push(message);
        this.displayMessage(message);
    }

    displayMessage(message) {
        const messagesContainer = document.getElementById('chatbot-messages');
        const messageDiv = document.createElement('div');
        messageDiv.className = `chatbot-message ${message.sender}`;
        
        const time = new Date(message.timestamp).toLocaleTimeString('en-US', {
            hour: '2-digit',
            minute: '2-digit'
        });

        messageDiv.innerHTML = `
            <div class="message-content">
                ${message.sender === 'bot' ? '<div class="bot-avatar">🤖</div>' : ''}
                <div class="message-bubble">
                    <p>${this.formatMessage(message.text)}</p>
                    <span class="message-time">${time}</span>
                </div>
            </div>
        `;

        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    formatMessage(text) {
        // Convert line breaks to <br>
        return text.replace(/\n/g, '<br>');
    }

    sendMessage() {
        const input = document.getElementById('chatbot-input');
        const userMessage = input.value.trim();

        if (!userMessage) return;

        // Add user message
        this.addMessage({
            text: userMessage,
            sender: 'user',
            timestamp: new Date()
        });

        input.value = '';

        // Show typing indicator
        this.showTypingIndicator();

        // Simulate bot response delay
        setTimeout(() => {
            this.hideTypingIndicator();
            const response = this.getResponse(userMessage);
            this.addMessage({
                text: response,
                sender: 'bot',
                timestamp: new Date()
            });
            // Speak the response
            this.speakResponse(response);
        }, 1000);
    }

    handleQuickAction(action) {
        const actions = {
            'registration': 'How do I register as a customer?',
            'packages': 'Tell me about package bookings',
            'parking': 'I need parking information',
            'hotel': 'Tell me about hotel accommodation'
        };

        const question = actions[action];
        if (question) {
            document.getElementById('chatbot-input').value = question;
            this.sendMessage();
        }
    }

    getResponse(userMessage) {
        const message = userMessage.toLowerCase();
        
        // Registration related
        if (message.includes('register') || message.includes('registration') || message.includes('sign up')) {
            return "To register as a customer:\n\n1. Click on 'Customer Registration' from the dashboard\n2. Fill in your details (Name, Email, Mobile, Aadhar, etc.)\n3. Submit the form\n\nYou'll receive a confirmation once registered. Need help with any specific step?";
        }

        // Package related
        if (message.includes('package') || message.includes('booking') || message.includes('tour')) {
            return "Our packages include:\n\n✅ Accommodation in top-rated hotels\n✅ All meals (Breakfast, Lunch, Dinner)\n✅ On-tour transport\n✅ Experienced tour managers\n✅ Best value itinerary\n✅ To and fro airfare\n\nClick on 'Package Booking' from the dashboard to see available packages and prices!";
        }

        // Parking related
        if (message.includes('parking') || message.includes('vehicle') || message.includes('car')) {
            return "Parking services available:\n\n🚗 2-Wheeler: ₹20/hour\n🚙 4-Wheeler: ₹40/hour\n🚛 Heavy Vehicle: ₹60/hour\n\nYou can:\n• Register for parking\n• Check parking allotment\n• View available slots\n\nClick 'Parking Registration' or 'Parking Allotment' from the dashboard!";
        }

        // Hotel related
        if (message.includes('hotel') || message.includes('accommodation') || message.includes('stay') || message.includes('room')) {
            return "Hotel accommodation includes:\n\n🏨 Comfortable and hygienic stays\n🏨 Various room types available\n🏨 Prime locations near Kumbh Mela sites\n🏨 All meals included\n\nClick on 'Hotel Registration' from the dashboard to book your stay!";
        }

        // Agent related
        if (message.includes('agent') || message.includes('contact agent')) {
            return "Our agents can help you with:\n\n• Package bookings\n• Customized itineraries\n• Special arrangements\n\nClick on 'Agents' from the dashboard to view our registered agents and their contact information!";
        }

        // Business related
        if (message.includes('business') || message.includes('shop') || message.includes('vendor')) {
            return "Business registration is available for:\n\n🏪 Shops and stalls\n🏪 Food vendors\n🏪 Service providers\n\nClick on 'Businesses' from the dashboard to register or view registered businesses!";
        }

        // Pricing/Cost related
        if (message.includes('price') || message.includes('cost') || message.includes('fee') || message.includes('charge')) {
            return "Pricing varies based on:\n\n• Package type and duration\n• Hotel category\n• Number of people\n• Vehicle type (for parking)\n\nPlease check the specific service pages for detailed pricing. Would you like information about a specific service?";
        }

        // Contact/Help related
        if (message.includes('contact') || message.includes('help') || message.includes('support') || message.includes('phone')) {
            return "For assistance, you can:\n\n📞 Contact our agents (view from 'Agents' section)\n📧 Check the contact information in your booking\n💬 Continue chatting with me for quick answers\n\nWhat specific help do you need?";
        }

        // Greetings
        if (message.includes('hello') || message.includes('hi') || message.includes('namaste') || message.includes('hey')) {
            return "Namaste! 🙏 Welcome to Kumbh Mela 2026. How can I assist you today? You can ask about:\n\n• Registration\n• Packages\n• Parking\n• Hotels\n• Agents\n• Businesses";
        }

        // Thank you
        if (message.includes('thank') || message.includes('thanks')) {
            return "You're welcome! 🙏 Happy to help. Is there anything else you'd like to know about Kumbh Mela services?";
        }

        // Default response
        return "I understand you're asking about: \"" + userMessage + "\"\n\nI can help you with:\n\n• Customer Registration\n• Package Bookings\n• Parking Services\n• Hotel Accommodation\n• Agent Information\n• Business Registration\n\nCould you please rephrase your question or use the quick action buttons above?";
    }

    showTypingIndicator() {
        const messagesContainer = document.getElementById('chatbot-messages');
        const typingDiv = document.createElement('div');
        typingDiv.id = 'typing-indicator';
        typingDiv.className = 'chatbot-message bot typing';
        typingDiv.innerHTML = `
            <div class="message-content">
                <div class="bot-avatar">🤖</div>
                <div class="message-bubble typing-bubble">
                    <div class="typing-dots">
                        <span></span>
                        <span></span>
                        <span></span>
                    </div>
                </div>
            </div>
        `;
        messagesContainer.appendChild(typingDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    hideTypingIndicator() {
        const typingIndicator = document.getElementById('typing-indicator');
        if (typingIndicator) {
            typingIndicator.remove();
        }
    }

    speakResponse(text) {
        // Check if speech synthesis is available
        if (!this.synthesis) {
            return;
        }

        // Stop any ongoing speech
        this.synthesis.cancel();

        // Clean text for speech (remove emojis and special formatting)
        const cleanText = text
            .replace(/🙏|✅|🚗|🚙|🚛|🏨|🏪|📞|📧|💬|🤖|🆔|👤|📱|📍|💰|🏢|🏷️|📜|🏬|🛣️/g, '')
            .replace(/\n/g, '. ')
            .replace(/\s+/g, ' ')
            .trim();

        if (cleanText) {
            const utterance = new SpeechSynthesisUtterance(cleanText);
            utterance.lang = 'en-US';
            utterance.rate = 0.9;
            utterance.pitch = 1;
            utterance.volume = 1;

            // Use a female voice if available
            const voices = this.synthesis.getVoices();
            const femaleVoice = voices.find(voice => 
                voice.name.includes('Female') || 
                voice.name.includes('Zira') || 
                voice.name.includes('Samantha')
            );
            if (femaleVoice) {
                utterance.voice = femaleVoice;
            }

            utterance.onstart = () => {
                // Visual feedback that bot is speaking
                const messages = document.querySelectorAll('.chatbot-message.bot:last-child .message-bubble');
                if (messages.length > 0) {
                    messages[messages.length - 1].classList.add('speaking');
                }
            };

            utterance.onend = () => {
                const messages = document.querySelectorAll('.message-bubble.speaking');
                messages.forEach(msg => msg.classList.remove('speaking'));
            };

            this.synthesis.speak(utterance);
        }
    }
}

// Load voices when available
if ('speechSynthesis' in window) {
    window.speechSynthesis.onvoiceschanged = () => {
        // Voices loaded
    };
}

// Initialize chatbot when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.kumbhMelaChatbot = new KumbhMelaChatbot();
});
