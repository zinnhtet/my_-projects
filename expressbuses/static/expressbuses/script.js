document.addEventListener("DOMContentLoaded", function() {
    // First search bar (From)
    const input = document.getElementById("cityInput");
    const suggestions = document.getElementById("suggestions");
    const originInput = document.getElementById("originInput");

    input.addEventListener("input", async function() {
        const query = input.value; // "Mun"

        if (query.length === 0) {
            suggestions.innerHTML = "";
            originInput.value = "";
            return;
        }

        try {
            const response = await fetch(`/expressbuses/search-cities/?q=${encodeURIComponent(query)}`);
            const data = await response.json();
            
            suggestions.innerHTML = "";

            data.forEach(city => {
                const li = document.createElement("li");
                li.textContent = city;
                li.style.cursor = "pointer";

                li.addEventListener("click", function() {
                    input.value = city;
                    originInput.value = city;
                    suggestions.innerHTML = "";
                });

                suggestions.appendChild(li);
            });
        } catch (error) {
            console.error("Error:", error);
        }
    });

    // Second search bar (To)
    const destinationInput = document.getElementById("destinationInput");
    const suggestionsTo = document.getElementById("suggestionsTo");
    const destinationInputHidden = document.getElementById("destinationInputHidden");

    destinationInput.addEventListener("input", async function() {
        const query = destinationInput.value;

        if (query.length === 0) {
            suggestionsTo.innerHTML = "";
            destinationInputHidden.value = "";
            return;
        }

        try {
            const response = await fetch(`/expressbuses/search-cities/?q=${encodeURIComponent(query)}`);
            const data = await response.json();
            
            suggestionsTo.innerHTML = "";

            data.forEach(city => {
                const li = document.createElement("li");
                li.textContent = city;
                li.style.cursor = "pointer";

                li.addEventListener("click", function() {
                    destinationInput.value = city;
                    destinationInputHidden.value = city;
                    suggestionsTo.innerHTML = "";
                });

                suggestionsTo.appendChild(li);
            });
        } catch (error) {
            console.error("Error:", error);
        }
    });

    // Handle form submission
    const searchForm = document.querySelector(".search-form");
    if (searchForm) {
        searchForm.addEventListener("submit", function(e) {
            // Ensure hidden fields are populated from visible inputs
            const fromCity = input.value.trim();
            const toCity = destinationInput.value.trim();
            
            if (!fromCity || !toCity) {
                e.preventDefault();
                alert("Please select both departure and destination cities.");
                return;
            }
            
            originInput.value = fromCity;
            destinationInputHidden.value = toCity;
        });
    }

    // Seat selection on select_seats page
    const seatGrid = document.querySelector('.bus-layout');
    const seatInput = document.getElementById('seat_id_input');
    if (seatGrid && seatInput) {
        seatGrid.addEventListener('click', function(event) {
            const button = event.target.closest('.seat-card');
            if (!button || button.classList.contains('seat-booked')) {
                return;
            }

            document.querySelectorAll('.seat-card.seat-selected').forEach(card => {
                card.classList.remove('seat-selected');
            });

            button.classList.add('seat-selected');
            seatInput.value = button.dataset.seatId;
        });
    }
});