async function sendMessage(){

    let input=document.getElementById("user-input");
    let chat=document.getElementById("chat-box");

    let message=input.value.trim();

    if(message===""){
        return;
    }

    chat.innerHTML+=`
        <div class="user-message">
            ${message}
        </div>
    `;

    input.value="";

    try{

        let response=await fetch("http://127.0.0.1:8000/chat",{

            method:"POST",

            headers:{
                "Content-Type":"application/json"
            },

            body:JSON.stringify({
                message:message
            })

        });

        let data=await response.json();

        chat.innerHTML+=`
            <div class="bot-message">
                ${data.bot_reply}
            </div>
        `;

        chat.scrollTop=chat.scrollHeight;

    }catch(error){

        chat.innerHTML+=`
            <div class="bot-message">
                Unable to connect to server.
            </div>
        `;

    }

}
function sendSuggestion(message){

    document.getElementById("user-input").value = message;

    sendMessage();

}