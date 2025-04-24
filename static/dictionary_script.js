function searchWord() {
  const input = document.getElementById('wordInput').value;

  fetch('/dictionary/search', {
      method: 'POST',
      headers: {
          'Content-Type': 'application/json',
      },
      body: JSON.stringify({ word: input }),
  })
  .then(response => {
      if (!response.ok) {
          throw new Error(`HTTP error! status: ${response.status}`);
      }
      return response.json();
  })
  .then(data => {
      const resultDiv = document.getElementById('result');
      let output = "";

      if (data.error) {
          output = `<strong>${data.error}</strong>`;
      } else {
          if (data.exact_matches.length > 0) {
              output += "<strong>Exact Matches:</strong><br><br>" + data.exact_matches.map(entry =>
                  `<div><b>${entry.Tulu}</b>: ${entry["Tulu meaning"]}</div>`
              ).join('<br>') + "<br><br>";
          }

          if (data.partial_matches.length > 0) {
              output += "<strong>Partial Matches:</strong><br><br>" + data.partial_matches.map(entry =>
                  `<div><b>${entry.Tulu}</b>: ${entry["Tulu meaning"]}</div>`
              ).join('<br>');
          }

          if (!output) {
              output = "<strong>No matches found.</strong>";
          }
      }

      resultDiv.innerHTML = output;
  })
  .catch(error => {
      console.error('Error:', error);
      document.getElementById('result').innerHTML = '<strong>An error occurred while searching. Please try again later.</strong>';
  });
}

document.getElementById("wordInput").addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        event.preventDefault(); // Prevent default form submission (if applicable)
        searchWord(); // Call the search function
    }
});

