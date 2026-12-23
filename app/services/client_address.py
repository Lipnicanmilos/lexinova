"""Podľa čoho limity rozlišujú návštevníkov."""
import ipaddress

from slowapi.util import get_remote_address
from starlette.requests import Request


def client_address(request: Request) -> str:
    """Adresa návštevníka: posledná verejná v `X-Forwarded-For`.

    Google hlavičku od návštevníka nechá a skutočnú adresu pridá na koniec.
    `request.client` je pri `--forwarded-allow-ips=*` (Dockerfile) naopak PRVÁ
    adresa, čiže čokoľvek, čo si návštevník vymyslí. Kto ju pri každej požiadavke
    zmenil, toho nezastavil žiadny limit (overené na produkcii 23. 12. 2026).

    Vnútorné adresy na konci preskakujeme: keby za návštevníka pribudla ešte
    adresa vnútorného servera, všetci by spadli do jedného spoločného limitu.
    """
    forwarded = ",".join(request.headers.getlist("x-forwarded-for"))
    for entry in reversed(forwarded.split(",")):
        try:
            address = ipaddress.ip_address(entry.strip())
        except ValueError:
            continue
        address = getattr(address, "ipv4_mapped", None) or address
        if not address.is_global:
            continue
        if address.version == 6:
            # Jedna domácnosť má celý blok /64 a zariadenie si v ňom adresu mení.
            return str(ipaddress.ip_network((address, 64), strict=False))
        return str(address)
    return get_remote_address(request)
