// script.js - Handles frontend logic for the AI Interview Feedback System

document.getElementById('submit-btn').addEventListener('click', async () => {
    const question = document.getElementById('question-text').textContent;
    const answer = document.getElementById('answer').value.trim();

    if (!answer) {
        alert('Please provide an answer before submitting.');
        return;
    }

    // Disable button during submission
    const submitBtn = document.getElementById('submit-btn');
    submitBtn.disabled = true;
    submitBtn.textContent = 'Evaluating...';

    try {
        const response = await fetch('http://localhost:8000/evaluate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                question: question,
                answer: answer
            })
        });

        if (!response.ok) {
            throw new Error('Failed to get feedback from server');
        }

        const feedback = await response.json();

        // Display feedback
        document.getElementById('score').textContent = feedback.score;
        document.getElementById('strengths').textContent = feedback.strengths;
        document.getElementById('weaknesses').textContent = feedback.weaknesses;
        document.getElementById('suggestions').textContent = feedback.suggestions;
        document.getElementById('feedback').style.display = 'block';

    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred while evaluating your answer. Please try again.');
    } finally {
        // Re-enable button
        submitBtn.disabled = false;
        submitBtn.textContent = 'Submit Answer';
    }
});