using System.Runtime.CompilerServices;
using Microsoft.Playwright;
using Riftbound;


class Program
{
    static async Task<IEnumerable<Card>> GetCardsFromSet(Set set)
    {
        var p = await Playwright.CreateAsync();
        var browser = await p.Webkit.LaunchAsync();
        var page = await browser.NewPageAsync();
        string page_url = $"https://www.ligariftbound.com.br/?view=cards/search&card=ed={set.ToString()}";
        await page.GotoAsync(page_url);
        await page.GetByTitle("Exibição em Lista").ClickAsync();
        var table_elements = page.Locator("table tbody tr td");
        await Assertions.Expect(table_elements.Last).ToBeVisibleAsync();
        return (await table_elements.AllTextContentsAsync()).Chunk(5).Select(row => Card.FromTableRow(set, row));
    }

    static async Task<int> Main(string[] args)
    {
        var allCards = (
            await GetCardsFromSet(Set.Origins)).Concat(
            await GetCardsFromSet(Set.ProvingGrounds)).Concat(
            await GetCardsFromSet(Set.Spiritforged)).Concat(
            await GetCardsFromSet(Set.Unleashed)
        ).ToArray();
        return 0;
    }
}

