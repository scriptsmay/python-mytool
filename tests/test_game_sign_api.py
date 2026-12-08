from models import GameRecord, UserAccount
from services.game_sign_api import BaseGameSign, PetitPlanetSign


def test_petit_planet_sign_registered_and_configured():
    assert PetitPlanetSign in BaseGameSign.available_game_signs
    assert PetitPlanetSign.name == "星布谷地"
    assert PetitPlanetSign.en_name == "PetitPlanet"
    assert PetitPlanetSign.act_id == "e202611241658231"
    assert PetitPlanetSign.game_id == 10
    assert PetitPlanetSign.url_reward == "https://api-takumi.mihoyo.com/event/luna/hyg/home"
    assert PetitPlanetSign.url_info == "https://api-takumi.mihoyo.com/event/luna/hyg/info"
    assert PetitPlanetSign.url_sign == "https://api-takumi.mihoyo.com/event/luna/hyg/sign"

    for headers in (PetitPlanetSign.headers_general, PetitPlanetSign.headers_reward):
        assert headers["x-rpc-signgame"] == "hyg"
        assert headers["Origin"] == "https://act.mihoyo.com"
        assert headers["Referer"] == "https://act.mihoyo.com/"


def test_petit_planet_sign_matches_game_record():
    account = UserAccount(device_id_ios="ios-dev", device_id_android="android-dev")
    assert "PetitPlanet" in account.game_sign_games

    record = GameRecord(
        has_role=True,
        game_id=10,
        game_role_id="103959178",
        nickname="TestPlayer",
        region="prod_gf_cn",
        level=1,
        region_name="星布谷地",
    )
    signer = PetitPlanetSign(account, [record])
    assert signer.has_record is True
    assert signer.url_reward == (
        "https://api-takumi.mihoyo.com/event/luna/hyg/home"
        "?lang=zh-cn&act_id=e202611241658231"
    )
    assert signer.url_info == (
        "https://api-takumi.mihoyo.com/event/luna/hyg/info"
        "?lang=zh-cn&act_id=e202611241658231&region=prod_gf_cn&uid=103959178"
    )
