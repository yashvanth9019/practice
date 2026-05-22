fetch("/graph")
.then(res => res.json())
.then(data => {
    let labels = [];
    let values = [];

    data.forEach(e => {
        labels.push(e.title);
        values.push(e.amount);
    });

    new Chart(document.getElementById("chart"), {
        type: "pie",
        data: {
            labels: labels,
            datasets: [{
                data: values
            }]
        }
    });
});
