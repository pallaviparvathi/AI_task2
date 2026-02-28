function getRecommendation(){

    let occasion = document.getElementById("occasion").value;
    let color = document.getElementById("color").value;

    if(occasion === "" || color === ""){
        alert("Please select both occasion and color");
        return;
    }

    fetch("/recommend",{
        method:"POST",
        headers:{
            "Content-Type":"application/json"
        },
        body: JSON.stringify({
            occasion: occasion,
            color: color
        })
    })
    .then(res => res.json())
    .then(data => {

        const grid = document.getElementById("results");
        grid.innerHTML = "";

        if(data.length === 0){
            grid.innerHTML = "<p>No matching dress found.</p>";
            return;
        }

        data.forEach(d => {

            const card = document.createElement("div");
            card.className = "card";

            card.innerHTML = `
                <img src="/static/images/${d.image}">
                <div class="card-body">
                    <h3>${d.name}</h3>
                    <span class="tag">${d.occasion}</span>
                    <span class="tag">${d.color}</span>
                </div>
            `;

            grid.appendChild(card);
        });
    });
}
