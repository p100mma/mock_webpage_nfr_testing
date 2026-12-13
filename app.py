from flask import Flask, jsonify

app = Flask(__name__)

ROOMS = [
    {"id": 1, "name": "Room A", "capacity": 20},
    {"id": 2, "name": "Room B", "capacity": 50},
    {"id": 3, "name": "Room C", "capacity": 100},
]


@app.get("/")
def index():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Room booking demo</title>
    </head>
    <body>
        <h1>Room booking demo</h1>
        <p>Available rooms:</p>
        <ul id="rooms"></ul>

        <script>
            fetch("/api/rooms")
                .then(response => response.json())
                .then(rooms => {
                    const list = document.getElementById("rooms");

                    rooms.forEach(room => {
                        const item = document.createElement("li");
                        item.textContent =
                            `${room.name} (capacity: ${room.capacity})`;
                        list.appendChild(item);
                    });
                });
        </script>
    </body>
    </html>
    """


@app.get("/api/rooms")
def list_rooms():
    return jsonify(ROOMS)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
