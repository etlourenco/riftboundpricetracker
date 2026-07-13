namespace Riftbound;


public class Set
{
    public static Set Origins { get { return new Set(_OriginsValue); } }
    public static Set ProvingGrounds { get { return new Set(_ProvingGroundsValue); } }
    public static Set Spiritforged { get { return new Set(_SpiritforgedValue); } }
    public static Set Unleashed { get { return new Set(_UnleashedValue); } }
    public static Set Vendetta { get { return new Set(_VendettaValue); } }

    public static Set FromString(string value)
    {
        return value switch
        {
            _OriginsValue => Origins,
            _ProvingGroundsValue => ProvingGrounds,
            _SpiritforgedValue => Spiritforged,
            _UnleashedValue => Unleashed,
            _VendettaValue => Vendetta,
            _ => throw new ArgumentException()
        };
    }
    override public string ToString()
    {
        return _value;
    }

    private Set(string value) {_value = value;}
    private string _value;
    
    private const string _OriginsValue = "OGN";
    private const string _ProvingGroundsValue = "OGS";
    private const string _SpiritforgedValue = "SFD";
    private const string _UnleashedValue = "UNL";
    private const string _VendettaValue = "VEN";
}


public class Rarity
{
    public static Rarity Common { get { return new Rarity(_CommonValue); } }
    public static Rarity Uncommon { get { return new Rarity(_UncommonValue); } }
    public static Rarity Rare { get { return new Rarity(_RareValue); } }
    public static Rarity Epic { get { return new Rarity(_EpicValue); } }
    public static Rarity Showcase { get { return new Rarity(_ShowcaseValue); } }

    public static Rarity FromString(string value)
    {
        return value switch
        {
            _CommonValue => Common,
            "T" => Common, // Tokens are Common
            _UncommonValue => Uncommon,
            _RareValue => Rare,
            _EpicValue => Epic,
            _ShowcaseValue => Showcase,
            "AA" => Showcase, // Alternate Arts are Showcase
            _ => throw new ArgumentException()
        };
    }
    override public string ToString()
    {
        return _value;
    }

    private Rarity(string value) {_value = value;}
    private string _value;

    private const string _CommonValue = "C";
    private const string _UncommonValue = "U";
    private const string _RareValue = "R";
    private const string _EpicValue = "E";
    private const string _ShowcaseValue = "S";
}


public class Card
{
    public Set? Set { get; set; }
    public string? Id { get; set; }
    public string? Name { get; set; }
    public Rarity? Rarity { get; set; }
    public double? MinPrice { get; set; }
    public double? MaxPrice { get; set; }
    public bool? Overnumbered { get; set; }
    public bool? AlternateArt { get; set; }
    public bool? Signed { get; set; }
    public bool? Oversized { get; set; }
    public bool Token { get { return Id.Contains("T"); } }
    public bool? AnyModifier { get { return Overnumbered | AlternateArt | Signed | Oversized | Token; } }

    public static Card FromTableRow(Set set, IReadOnlyList<string> rowCols)
    {
        string rawName = rowCols[1];
        var card = new Card();
        card.Set = set;
        card.Id = rowCols[0];
        card.Name = rawName.Split("(")[0].Trim();
        card.Rarity = Rarity.FromString(rowCols[2]);
        card.MinPrice = double.Parse(rowCols[3].Replace("R$","").Replace(".","").Trim());
        card.MaxPrice = double.Parse(rowCols[4].Replace("R$","").Replace(".","").Trim());
        card.Overnumbered = rawName.Contains("(Overnumbered)");
        card.AlternateArt = rawName.Contains("(Alternate Art)");
        card.Signed = rawName.Contains("(Signature)");
        card.Oversized = rawName.Contains("(Oversized)");
        return card;
    }
}

