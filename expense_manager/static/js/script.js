document.addEventListener('DOMContentLoaded', () => {
    // 1. Load Chart Data
    fetch('/graph')
        .then(response => response.json())
        .then(data => {
            if(data.length === 0) return;

            const labels = data.map(item => item.title);
            const amounts = data.map(item => item.amount);

            const ctx = document.getElementById('chart').getContext('2d');
            new Chart(ctx, {
                type: 'doughnut',
                data: {
                    labels: labels,
                    datasets: [{
                        label: 'Expenses',
                        data: amounts,
                        backgroundColor: [
                            'rgba(99, 102, 241, 0.8)',
                            'rgba(16, 185, 129, 0.8)',
                            'rgba(239, 68, 68, 0.8)',
                            'rgba(245, 158, 11, 0.8)',
                            'rgba(139, 92, 246, 0.8)'
                        ],
                        borderColor: 'rgba(255, 255, 255, 0.1)',
                        borderWidth: 2
                    }]
                },
                options: {
                    responsive: true,
                    plugins: {
                        legend: {
                            labels: { color: '#f8fafc' },
                            position: 'right'
                        }
                    }
                }
            });
        });

    // 2. Calculate Button Logic
    const calcBtn = document.getElementById('calculate-btn');
    if (calcBtn) {
        calcBtn.addEventListener('click', () => {
            let total = 0;
            const expenseElements = document.querySelectorAll('.expense-amount');
            expenseElements.forEach(el => {
                total += parseFloat(el.getAttribute('data-amount') || 0);
            });

            const allowanceStr = document.getElementById('allowance-display').innerText;
            const allowance = parseFloat(allowanceStr || 0);

            const remaining = allowance - total;

            document.getElementById('total-expenses-display').innerText = total.toFixed(2);
            document.getElementById('remaining-balance-display').innerText = remaining.toFixed(2);
            
            const remainingEl = document.getElementById('remaining-balance-display');
            if(remaining < 0) {
                remainingEl.style.color = '#ef4444'; // danger red
            } else {
                remainingEl.style.color = '#10b981'; // success green
            }
        });
    }
});
