/* Sahayak AI — Speech Engine (Web Speech API wrapper) */
const Speech = {
    recognition: null,
    synthesis: window.speechSynthesis,
    isRecording: false,
    init() {
        const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
        if (SR) {
            this.recognition = new SR();
            this.recognition.lang = 'hi-IN';
            this.recognition.continuous = false;
            this.recognition.interimResults = true;
        }
    },
    startListening(onResult, onEnd) {
        if (!this.recognition) { onEnd && onEnd('Speech recognition not available'); return; }
        this.isRecording = true;
        let finalText = '';
        this.recognition.onresult = (e) => {
            let interim = '', final = '';
            for (let i = e.resultIndex; i < e.results.length; i++) {
                if (e.results[i].isFinal) final += e.results[i][0].transcript;
                else interim += e.results[i][0].transcript;
            }
            if (final) finalText = final;
            onResult && onResult(interim || final, !!final);
        };
        this.recognition.onend = () => { this.isRecording = false; onEnd && onEnd(finalText); };
        this.recognition.onerror = (e) => { this.isRecording = false; onEnd && onEnd('', e.error); };
        this.recognition.start();
    },
    stopListening() { if (this.recognition && this.isRecording) this.recognition.stop(); },
    speak(text, lang = 'hi-IN') {
        if (!this.synthesis) return;
        this.synthesis.cancel();
        const u = new SpeechSynthesisUtterance(text);
        u.lang = lang; u.rate = 0.9; u.pitch = 1;
        this.synthesis.speak(u);
    }
};
Speech.init();
