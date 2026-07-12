from __future__ import annotations
from typing import Sequence, Iterable
from enum import StrEnum
from itertools import batched, chain
from playwright.sync_api import sync_playwright, expect
from dataclasses import dataclass


class Collection(StrEnum):
    ORIGINS = "OGN"
    PROVING_GROUNDS = "OGS"
    SPIRITFORGED = "SFD"
    UNLEASHED = "UNL"
    VENDETTA = "VEN"

class Rarity(StrEnum):
    COMMON = "C"
    UNCOMMON = "U"
    RARE = "R"
    EPIC = "E"
    SHOWCASE = "S"
    TOKEN = "T"

    @classmethod
    def _missing_(cls, value):
        if value == "AA":
            return Rarity.SHOWCASE
        raise ValueError(f"Can't create Rarity from value {value}")

@dataclass
class Card:
    Collection: Collection
    Id: str
    Name: str
    Rarity: Rarity
    MinPrice: float
    MaxPrice: float
    Overnumbered: bool
    AlternateArt: bool
    Signed: bool
    Oversized: bool
    
    @staticmethod
    def FromTableRow(collection: Collection, row_cols: Sequence[str]) -> Card:
        assert len(row_cols) == 5, "Expected table row to have 5 columns."
        assert all(type(c) is str for c in row_cols), "Expected all row columns to be strings."
        raw_name = row_cols[1]
        trim_name = raw_name.split("(")[0].strip()
        is_overnumbered = "(Overnumbered)" in raw_name
        is_alternate_art = "(Alternate Art)" in raw_name
        is_signed = "(Signature)" in raw_name
        is_oversized = "(Oversized)" in raw_name
        min_price = float(row_cols[3].removeprefix("R$").replace(".","").replace(",",".").strip())
        max_price = float(row_cols[4].removeprefix("R$").replace(".","").replace(",",".").strip())
        return Card(
            collection,
            row_cols[0],
            trim_name,
            Rarity(row_cols[2]),
            min_price,
            max_price,
            is_overnumbered,
            is_alternate_art,
            is_signed,
            is_oversized
        )

    @property
    def Token(self) -> bool:
        return "T" in self.Id

    def AnyModifier(self) -> bool:
        return self.Overnumbered or self.AlternateArt or self.Signed or self.Oversized or self.Token

class LigaRiftboundScrapper:
    def __init__(self):
        pass

    def GetCardsFromSet(self, collection: Collection) -> Iterable[Card]:
        with sync_playwright() as play:
            with play.webkit.launch() as browser:
                with browser.new_page() as page:
                    page_url = rf"https://www.ligariftbound.com.br/?view=cards/search&card=ed={str(collection)}"
                    page.goto(page_url)
                    page.get_by_title("Exibição em Lista").click()
                    table_elements = page.locator("table tbody tr td")
                    expect(table_elements.last).to_be_visible()
                    for row in batched(table_elements.all_text_contents(), 5):
                        yield Card.FromTableRow(collection, row)


scrapper = LigaRiftboundScrapper()
all_cards = list(chain(
    scrapper.GetCardsFromSet(Collection.ORIGINS),
    scrapper.GetCardsFromSet(Collection.PROVING_GROUNDS),
    scrapper.GetCardsFromSet(Collection.SPIRITFORGED),
    scrapper.GetCardsFromSet(Collection.UNLEASHED)
))


pass
