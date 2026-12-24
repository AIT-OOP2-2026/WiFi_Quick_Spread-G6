from segno import helpers
from module.input_check import input_check


def qr_generate(SSID, password):
    if not input_check(SSID) or not input_check(password):
        return None

    qr = helpers.make_wifi(
        ssid=SSID,
        password=password,
        security="WPA"
    )

    path = "qr_image/wifi_qr.png"
    qr.save(path, scale=8)

    return path