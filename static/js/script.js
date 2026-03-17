document.addEventListener('DOMContentLoaded', function() {
    const generateBtn = document.getElementById('generateBtn');
    const timerDiv = document.getElementById('timer');
    const codeDisplay = document.getElementById('codeDisplay');
    const codeInput = document.getElementById('codeInput');
    const verifyBtn = document.getElementById('verifyBtn');
    const message = document.getElementById('message');
    let countdownInterval = null;

    function clearTimer() {
        if (countdownInterval) {
            clearInterval(countdownInterval);
            countdownInterval = null;
        }
    }

    if (generateBtn) {
        generateBtn.addEventListener('click', function() {
            clearTimer();
            let timeLeft = 3;
            timerDiv.textContent = timeLeft;
            codeDisplay.textContent = '';
            codeInput.value = '';
            message.textContent = '';

            countdownInterval = setInterval(() => {
                timeLeft -= 1;
                timerDiv.textContent = timeLeft;
                if (timeLeft <= 0) {
                    clearInterval(countdownInterval);
                    countdownInterval = null;
                    timerDiv.textContent = '';
                    fetch('/generate_code', { method: 'POST' })
                        .then(response => {
                            if (!response.ok) throw new Error(`HTTP ${response.status}`);
                            return response.json();
                        })
                        .then(data => {
                            codeDisplay.textContent = data.code;
                        })
                        .catch(error => {
                            console.error('Generate error:', error);
                            message.style.color = 'red';
                            message.textContent = 'Failed to generate code.';
                        });
                }
            }, 1000);
        });
    }

    if (verifyBtn) {
        verifyBtn.addEventListener('click', function() {
            const userCode = codeInput.value.trim();
            if (!userCode) {
                message.style.color = 'red';
                message.textContent = 'Please enter the code.';
                return;
            }
            verifyBtn.disabled = true;
            verifyBtn.style.opacity = '0.5';
            message.textContent = 'Verifying...';

            fetch('/verify_code', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ code: userCode })
            })
            .then(async response => {
                if (!response.ok) {
                    const text = await response.text();
                    throw new Error(`HTTP ${response.status}: ${text.substring(0,100)}`);
                }
                return response.json();
            })
            .then(data => {
                if (data.success) {
                    message.style.color = 'green';
                    message.textContent = 'Verification successful! Redirecting...';
                    let count = 3;
                    const redirectInterval = setInterval(() => {
                        message.textContent = `Redirecting in ${count}...`;
                        count -= 1;
                        if (count < 0) {
                            clearInterval(redirectInterval);
                            window.location.href = data.redirect;
                        }
                    }, 1000);
                } else {
                    message.style.color = 'red';
                    message.textContent = data.error || 'Verification failed.';
                    verifyBtn.disabled = false;
                    verifyBtn.style.opacity = '1';
                }
            })
            .catch(error => {
                console.error('Verify error:', error);
                message.style.color = 'red';
                message.textContent = 'An error occurred. Check console.';
                verifyBtn.disabled = false;
                verifyBtn.style.opacity = '1';
            });
        });
    }
});