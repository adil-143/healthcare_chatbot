const sendBtn = document.getElementById("send");
const msgInput = document.getElementById("message");
const chatWindow = document.getElementById("chat-window");

function appendMessage(text, cls="bot"){
  const d = document.createElement("div");
  d.className = "msg " + (cls === "user" ? "user" : "bot");
  d.innerText = text;
  chatWindow.appendChild(d);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

async function sendMessage(){
  const text = msgInput.value.trim();
  if(!text) return;
  appendMessage(text, "user");
  msgInput.value = "";
  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: {"Content-Type":"application/json"},
      body: JSON.stringify({message: text})
    });
    const data = await res.json();
    appendMessage(data.response || "Sorry, no response.");
  } catch (err) {
    appendMessage("Error: could not reach server.");
  }
}

sendBtn.addEventListener("click", sendMessage);
msgInput.addEventListener("keypress", function(e){
  if(e.key === "Enter") sendMessage();
});
