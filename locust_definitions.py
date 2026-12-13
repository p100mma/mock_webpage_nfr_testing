from locust import HttpUser, task, between

#definiujemy sobie symulację użytkownika
class RoomBookingUser(HttpUser):
    # ile czasu ma czekać między wykonywaniem zadanych mu tasków
    # losowy czas między 1 a 3 sekundami
    wait_time = between(1, 3)

    # task 1: sprawdzenie dostępności 
    # 80% wysyłanych zapytań
    @task(8)
    def browse_rooms(self):
        self.client.get("/api/rooms")

    # task 2: otwieranie strony domowej
    # 20% wysyłanych zapytań
    @task(2)
    def open_homepage(self):
        self.client.get("/")

    #dekoratory definują nam, że określone metody to zadania, które ma wykonywać symulowany użytkownik
    #liczba w () to proporcja , ile mniej więcej zadań danego typu ma wykonać użytkownik RoomBookingUser
    # można równie dobrze podać np 16 i 4 
