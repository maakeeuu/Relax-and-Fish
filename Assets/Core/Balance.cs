namespace Relax
{
    // Array positions are save IDs. Append new entries instead of reordering old ones.
    public static partial class Book
    {
        public static readonly string[] Worlds = {
            "Ивовая заводь", "Янтарный пролив", "Сосновые ключи", "Залив фонарей", "Ледяная гавань",
            "Лунный прилив", "Кольца Оры", "Туманность мака", "Стеклянный спутник", "Колыбель звёзд"
        };
        public static readonly string[] Rarities = {
            "Обычный", "Необычный", "Редкий", "Эпический", "Мифический", "Легендарный", "Изысканный",
            "Совершенный", "Солнечный", "Лунный", "Древний", "Первозданный", "Богоподобный", "Высший", "Запредельный"
        };
        public static readonly string[] Mutations = {
            "Золотой", "Токсичный", "Стеклянный", "Матрица", "Алмазный", "Алый",
            "Северное сияние", "Призматический", "Галактический", "Тёмная материя", "Небесный"
        };
        public static readonly string[] Events = { "Красная луна", "Звёздный дождь", "Цветение" };
        public static readonly string[] Upgrades = { "Вес", "Дальность", "Глубина" };
        public const int MaxUpgrade = 4;
        public const int AutoPrice = 6500;
        public const int TicketPity = 32;
        public const float ScrollChance = .22f;
        public const float UpgradeStep = .10f;
        public const int DaySeconds = 1200;
        public const int Heirloom = 14;
        public const int FestivalRod = 11;
        public const int InitialCoins = 35;
        public const int BaitPack = 3;
        public const int ReelWorld = 3;
        public const int ReplacementFee = 1;
        public const float RareCharmRatio = .58f;
        public const float OrdinaryMutationRatio = .51f;
        public const float GreaterMutationRatio = .59f;
        public const float MutantXP = 1.5f;
        public static readonly int[] FamilyFirst = { 24, 26 };
        public static readonly int[] FamilySecond = { 25, 27 };
        public static readonly int[] LevelRewards = { 5, 6, 7, 8, 9 };
        public static readonly int[] Fares = { 0, 8600, 13900, 25700, 58000, 95000, 139000, 227000, 345000, 575000 };
        public static readonly float[] Market = { 1, 1.65f, 2.45f, 3.8f, 5.85f, 9.1f, 14f, 21.5f, 33f, 51f };
        public static readonly int[] EventStart = { 785, 1010, 234 };
        public static readonly int[] EventEnd = { 940, 1160, 405 };
        public static readonly int[] EventRarity = { 4, 5, 3 };
        public static readonly float[] Multiplier = { 1.5f, 1.9f, 2.4f, 3f, 3.8f, 4.7f, 5.9f, 7.3f, 9f, 11f, 14f };
        public static readonly float[] Mass = { 1.07f, 1.14f, 1.22f, 1.31f, 1.41f, 1.52f, 1.64f, 1.77f, 1.91f, 2.06f, 2.23f };
        public static readonly int[] BasePrice = { 8, 12, 18, 26, 38, 55, 81, 118, 166, 230, 315, 425, 570, 760, 1000 };
        public static readonly int[] BaseXp = { 4, 6, 9, 13, 18, 24, 31, 39, 49, 61, 75, 92, 113, 139, 171 };
        public static readonly int[] PerRarity = { 3, 3, 3, 3, 3, 3, 2, 2, 2, 2, 1, 1, 1, 1, 1 };
        public static readonly int[] FishGroup = { 0, 1, 1, 2, 2, 3, 3, 4, 4, 5 };
        public static readonly int[] BaitItems = { 10, 11, 12 };
        public static readonly int[] LootItems = { 1, 2, 3, 4, 5, 6, 7, 8, 9 };
        public static readonly int[] LootWeights = { 22, 2, 23, 3, 18, 9, 11, 6, 6 };

        public static readonly Rod[] Rods;
        public static readonly Species[] Fish;
        public static readonly Charm[] Charms;
        public static readonly Goal[] Goals;
        public static readonly Item[] Items;
        public static readonly int[] RarityStart;

        static Book()
        {
            Rods = RodCatalog();
            Charms = CharmCatalog();
            Goals = GoalCatalog();
            Items = ItemCatalog();
            RarityStart = new int[PerRarity.Length + 1];
            for (int i = 0; i < PerRarity.Length; i++)
                RarityStart[i + 1] = RarityStart[i] + PerRarity[i];
            Fish = FishCatalog();
        }

        public static int SpeciesId(int world, int col) =>
            col < 31 ? FishGroup[world] * 31 + col : 186 + world * Events.Length + col - 31;

        public static int Need(int level) => 70 + 25 * System.Math.Min(level, 1000);

        public static float RarityRatio(float luck, float depth, float range)
        {
            double reach = (depth + range) / (75.0 + depth + range);
            double goodLuck = luck / (luck + 2.0);
            return (float)(.392 + .129 * reach + .148 * goodLuck);
        }

        public static float Quality(float luck, float depth, float range)
        {
            return (RarityRatio(luck, depth, range) - .392f) / .277f;
        }

        public static float CircuitBonus(int count) => .025f * System.Math.Min(20, count);
        public static double NaturalMutation(float quality) => .012 + .025 * quality;
        public static double NaturalMutationRatio(float quality) => .48 + .13 * quality;
        public static double ExtraItemChance(float quality, int bait) => .31 + .21 * quality + (bait >= 11 ? .26 : 0);
        public static double TicketChance(float quality, int bait) => .022 + .026 * quality + (bait == 12 ? .08 : 0);
        public static double SeasonalPotionChance(float quality, int bait) => .095 + .08 * quality + (bait == 11 ? .12 : 0);
        public const double SeasonalFishShare = .58;
        public static float LootWeight(int i, int bait, float quality)
        {
            int id = LootItems[i];
            bool target = id >= 5 ? bait == 11 : bait == 12;
            return LootWeights[i] * (1f + .4f * quality * Items[id].rarity) * (target ? 3f : 1f);
        }

        public static double PriceBySize(float kg, float max) => .75 + .7 * kg / max;
        public static double UpgradePrice(int price, int tier) => System.Math.Max(25, price * .12) * (1 + tier * .8);
    }
}
