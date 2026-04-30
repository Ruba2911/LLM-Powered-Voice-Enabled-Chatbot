const micBtn = document.querySelector(".voice")
const input = document.getElementById("message-input")

let recognition

if ('webkitSpeechRecognition' in window || 'SpeechRecognition' in window) {

const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition

recognition = new SpeechRecognition()

recognition.lang = "en-US"
recognition.continuous = false
recognition.interimResults = false

micBtn.onclick = () => {

micBtn.classList.add("recording")

recognition.start()

}

recognition.onresult = function(event){

const text = event.results[0][0].transcript

input.value = text

micBtn.classList.remove("recording")

}

recognition.onerror = function(){

micBtn.classList.remove("recording")

alert("Voice recognition failed")

}

recognition.onend = function(){

micBtn.classList.remove("recording")

}

} 