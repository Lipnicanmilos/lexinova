"""Rate limiting registrácie: 60 za hodinu z jednej IP.

Pôvodných 5 za hodinu zablokovalo spolužiakov na školskej wifi, lebo celá škola
(aj internát či mobilný operátor) ide na internet spoza jednej adresy.
"""
from app.services.runtime import limiter


def test_register_lets_a_whole_class_in_and_then_stops(rate_limited_client):
    limiter.reset()
    c = rate_limited_client

    def register(email):
        return c.post("/api/v1/register", json={"email": email, "password": "Abcdef12"})

    assert register("rl@example.com").status_code == 200
    # Obsadený e-mail sa do limitu počíta tiež a nestojí hashovanie hesla,
    # takže test nemusí zakladať šesťdesiat účtov.
    statuses = {register("rl@example.com").status_code for _ in range(59)}
    assert statuses == {400}

    blocked = register("rl-61@example.com")
    assert blocked.status_code == 429
    limiter.reset()


def test_register_page_explains_the_limit(client):
    """Odpoveď 429 nemá `detail`, bez vlastnej vety by človek videl len
    „Registrácia zlyhala.“ a nevedel, že cez Google to ide."""
    page = client.get("/register").text
    assert "res.status === 429" in page
    assert "pokračuj cez Google" in page
