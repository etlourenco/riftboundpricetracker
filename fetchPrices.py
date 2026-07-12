from __future__ import annotations
from typing import Sequence, Iterable
from enum import StrEnum
from itertools import batched, chain
from playwright.sync_api import sync_playwright, expect


class Set(StrEnum):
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

class Card:
    def __init__(self, set:Set=None, id:str="", name:str="", rarity:Rarity=None, min_price:float=0.0, max_price:float=0.0):
        self.Set = set
        self.Id = id
        self.Name = name
        self.Rarity = rarity
        self.MinPrice = min_price
        self.MaxPrice = max_price
    
    @staticmethod
    def FromTableRow(set: Set, row_cols: Sequence[str]) -> Card:
        assert len(row_cols) == 5, "Expected table row to have 5 columns."
        assert all(type(c) is str for c in row_cols), "Expected all row columns to be strings."
        trim_name = row_cols[1].split("(")[0].strip()
        min_price = float(row_cols[3].removeprefix("R$").replace(".","").replace(",",".").strip())
        max_price = float(row_cols[4].removeprefix("R$").replace(".","").replace(",",".").strip())
        return Card(set, row_cols[0], trim_name, Rarity(row_cols[2]), min_price, max_price)


class LigaRiftboundScrapper:
    def __init__(self):
        pass

    def GetCardsFromSet(self, set: Set) -> Iterable[Card]:
        with sync_playwright() as play:
            with play.webkit.launch() as browser:
                with browser.new_page() as page:
                    page_url = rf"https://www.ligariftbound.com.br/?view=cards/search&card=ed={str(set)}"
                    page.goto(page_url)
                    page.get_by_title("Exibição em Lista").click()
                    table_elements = page.locator("table tbody tr td")
                    expect(table_elements.last).to_be_visible()
                    for row in batched(table_elements.all_text_contents(), 5):
                        yield Card.FromTableRow(set, row)


scrapper = LigaRiftboundScrapper()
all_cards = list(chain(
    scrapper.GetCardsFromSet(Set.ORIGINS),
    scrapper.GetCardsFromSet(Set.PROVING_GROUNDS),
    scrapper.GetCardsFromSet(Set.SPIRITFORGED),
    scrapper.GetCardsFromSet(Set.UNLEASHED)
))

pass
