from pathlib import Path

from segno import helpers
from module.input_check import input_check


QR_IMAGE_PATH = Path(__file__).resolve().parents[1] / "image_qr" / "wifi_qr.png"


def qr_generate(SSID, password):
    if not input_check(SSID) or not input_check(password):
        return None

    qr = helpers.make_wifi(
        ssid=SSID,
        password=password,
        security="WPA"
    )

    QR_IMAGE_PATH.parent.mkdir(parents=True, exist_ok=True)
    qr.save(QR_IMAGE_PATH, scale=8)

    return str(QR_IMAGE_PATH)
