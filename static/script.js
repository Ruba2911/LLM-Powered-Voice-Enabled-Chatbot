const input = document.getElementById("message-input")
const messages = document.getElementById("messages")

/* =========================
UNLOCK AUDIO (BROWSER POLICY)
========================= */
document.body.addEventListener("click", () => {
    speechSynthesis.resume()
}, { once: true })

/* =========================
ENTER KEY SEND
========================= */
input.addEventListener("keydown", function(e){
    if(e.key === "Enter"){
        sendMessage()
    }
})

/* =========================
ADD MESSAGE (MARKDOWN FIXED)
========================= */
function addMessage(role, text, isImage=false){

    const row = document.createElement("div")
    row.className = "message-row " + role

    const bubble = document.createElement("div")
    bubble.className = "message " + role

    if(isImage){
        const img = document.createElement("img")
        img.src = text
        img.className = "chat-image"
        bubble.appendChild(img)
    } else {
        // ✅ Proper Markdown rendering
        bubble.innerHTML = marked.parse(text)
    }

    row.appendChild(bubble)
    messages.appendChild(row)

    // smooth scroll
    messages.scrollTo({
        top: messages.scrollHeight,
        behavior: "smooth"
    })
}

/* =========================
IMAGE STATE
========================= */
let selectedImage = null

/* =========================
UPLOAD IMAGE
========================= */
function uploadImage(){

    const fileInput = document.createElement("input")
    fileInput.type = "file"
    fileInput.accept = "image/*"

    fileInput.click()

    fileInput.onchange = function(){

        const file = fileInput.files[0]
        if(!file) return

        selectedImage = file

        const reader = new FileReader()

        reader.onload = function(e){
            document.getElementById("preview-img").src = e.target.result
            document.getElementById("image-preview").classList.remove("hidden")
        }

        reader.readAsDataURL(file)
    }
}

/* =========================
REMOVE IMAGE
========================= */
function removeImage(){
    selectedImage = null
    document.getElementById("image-preview").classList.add("hidden")
}

/* =========================
SEND MESSAGE (FINAL)
========================= */
let isSending = false

async function sendMessage(){

    if(isSending) return   // prevent spam
    isSending = true

    const text = input.value.trim()

    // nothing entered
    if(!text && !selectedImage){
        isSending = false
        return
    }

    // no chat → redirect
    if(!CHAT_ID){
        window.location = "/new_chat"
        return
    }

    // show user text
    if(text){
        addMessage("user", text)
    }

    // show image
    if(selectedImage){

        const reader = new FileReader()

        reader.onload = function(e){
            addMessage("user", e.target.result, true)
        }

        reader.readAsDataURL(selectedImage)

        const formData = new FormData()
        formData.append("image", selectedImage)
        formData.append("chat_id", CHAT_ID)

        await fetch("/upload_image",{
            method:"POST",
            body:formData
        })

        removeImage()
    }

    input.value = ""

    // AI response
    if(text){

        try{

            const response = await fetch("/ask",{
                method:"POST",
                headers:{
                    "Content-Type":"application/json"
                },
                body:JSON.stringify({
                    message:text,
                    chat_id:CHAT_ID
                })
            })

            if(!response.ok){
                throw new Error("Server error")
            }

            const data = await response.json()

            console.log("AI:", data)

            // ✅ display formatted response
            addMessage("assistant", data.reply)

            // 🔊 audio
            if(data.audio){

                const audio = new Audio(data.audio + "?t=" + Date.now())

                audio.play().catch(() => {
                    document.body.addEventListener("click", () => {
                        audio.play()
                    }, { once: true })
                })
            }

        } catch(err){
            console.error("Send error:", err)
            alert("Failed to send message")
        }
    }

    isSending = false
}

/* =========================
CHAT NAVIGATION
========================= */

function newChat(){
    window.location = "/new_chat"
}

function loadChat(id){
    window.location = "/chat/" + id
}

/* =========================
CHAT MENU
========================= */

function toggleMenu(id){
    const menu = document.getElementById("menu-"+id)
    menu.style.display =
        menu.style.display === "block" ? "none" : "block"
}

function renameChat(id){

    const name = prompt("Enter new name")
    if(!name) return

    fetch("/rename_chat",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({id:id, name:name})
    }).then(()=>location.reload())
}

function deleteChat(id){

    if(!confirm("Delete this chat?")) return

    fetch("/delete_chat",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({id:id})
    }).then(()=>location.reload())
}

function pinChat(id){

    fetch("/pin_chat",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body:JSON.stringify({id:id})
    }).then(()=>location.reload())
}

function shareChat(id){

    const url = window.location.origin + "/chat/" + id
    navigator.clipboard.writeText(url)

    alert("Chat link copied!")
}