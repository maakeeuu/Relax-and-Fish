using System;
using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using System.Text.Json;
using Relax;
using static Relax.Book;

static class Program
{
    static int checks;
    static void Check(bool success, string condition)
    {
        if (!success) throw new Exception(condition);
        checks++;
    }

    static void Main(string[] args)
    {
        CultureInfo.CurrentCulture = CultureInfo.InvariantCulture;
        Catalog();
        Enchantments();
        Progression();
        EventsAndRecovery();
        Samples();
        int seeds = args.Length > 0 ? int.Parse(args[0]) : 96;
        for (int strategy = 0; strategy < 3; strategy++) Journeys(seeds, strategy);
        Console.WriteLine($"Passed {checks} assertions.");
    }

    static void Catalog()
    {
        Check(Worlds.Length == 10 && Fish.Length == 216 && Events.Length == 3, "catalogue shape");
        Check(Fish.Select(x => x.name).Distinct().Count() == Fish.Length, "species names");
        for (int w = 0; w < Worlds.Length; w++)
        {
            int[] counts = new int[Rarities.Length];
            for (int col = 0; col < 34; col++)
            {
                Species f = Fish[SpeciesId(w, col)];
                int sprite = w > 0 && FishGroup[w] == FishGroup[w-1] && col >= 31 ? col + 3 : col;
                Check(f.col == sprite && f.row == FishGroup[w] && f.max > f.min && f.min > 0, "sprite and mass");
                Check(f.name.Length > 2 && f.description.Length > 8, "field guide");
                if (col < 31) counts[f.rarity]++;
                else Check(f.rarity == EventRarity[col - 31], "festival rarity");
            }
            Check(counts.SequenceEqual(PerRarity), "rarity groups");
        }
        foreach (Charm c in Charms)
        {
            int downsides = new[] { c.luck < 0, c.xp < 0, c.kg < 0, c.locked, c.noLoot }.Count(x => x);
            int benefits = new[] { c.luck > 0, c.xp > 0, c.kg > 0, c.sale > 0, c.slots > 0 }.Count(x => x);
            Check(downsides <= 1 && downsides + benefits > 0 && downsides + benefits <= 2, "charm structure");
        }
        for (int i = 1; i < Mass.Length; i++)
            Check(Mass[i] > Mass[i - 1] && Multiplier[i] > Multiplier[i - 1], "mutation order");
        Check(RarityRatio(1, 25, 30) > RarityRatio(1, 25, 15) && RarityRatio(1, 25, 30) > RarityRatio(1, 10, 30), "distance scaling");
    }

    static void Enchantments()
    {
        var p = new Profile { world = 1, unlocked = 1, coins = 100000 };
        var e = new Economy(p, 5123);
        p.bag[3] = p.bag[4] = 100000;
        for (int i = 0; i < 20000; i++)
        {
            RodState r = p.rods[0] = new RodState { owned = true };
            if (i % 2 == 0)
            {
                e.Enchant(false);
                int first = r.first;
                Check(first >= 0 && r.second == -1, "single");
                if (e.Stats().locked)
                {
                    int before = p.bag[4];
                    e.Enchant(true);
                    Check(first == r.first && r.second == -1 && p.bag[4] == before, "seal");
                    continue;
                }
                e.Enchant(true);
                Check(first == r.first && r.second >= 0, "complete pair");
            }
            else e.Enchant(true);
            Check(r.first >= 0 && r.second >= 0, "double");
            Charm a = Charms[r.first], b = Charms[r.second];
            Check(a.kg * b.kg >= 0 && a.xp * b.xp >= 0 && a.luck * b.luck >= 0, "no conflict");
            if (e.Stats().locked) continue;
            int old = r.first, second = r.second;
            e.Enchant(false);
            Check(old != r.first && second == r.second, "recover first slot");
            if (e.Stats().locked) continue;
            old = r.first;
            e.Enchant(true);
            Check(old != r.first && second != r.second, "reroll both");
        }
        p.rods[0] = new RodState { owned = true, first = Array.FindIndex(Charms, c => c.noLoot) };
        p.coins = 0;
        e.BeginCast();
        Check(e.Spawn(3, 5, true) == null, "curse");
        var fish = e.Spawn(3, 5);
        while (fish.kg > e.Stats().kg) fish = e.Spawn(3, 5);
        e.Land(new List<Catch> { fish });
        e.Sell();
        e.Replace();
        Check(p.coins >= 0 && !e.Stats().noLoot, "starter recovery");
        p.dryCasts = TicketPity;
        e.BeginCast();
        Check(e.Spawn(3, 5, true).item == 0, "guaranteed ticket");
        e.Land(new List<Catch>());
        e.BeginCast();
        Check(e.Spawn(3, 5, true).item == 0, "missed ticket");
    }

    static void Progression()
    {
        var p = new Profile { coins = 10000000 };
        var e = new Economy(p, 751);
        e.Travel(1);
        Check(p.world == 0, "need ticket");
        e.Buy(10);
        Check(p.bag[10] == 3, "bait bundle");
        e.Use(10);
        float luck = e.BeginCast().luck;
        Check(p.bag[10] == 2 && luck > 1, "bait consumption");
        var fish = e.Spawn(12, 12);
        e.Land(new List<Catch>{fish});
        Check(p.album[fish.species] == 1 && p.record[fish.species] == fish.kg, "museum");
        fish.favorite = true;
        e.Sell();
        Check(p.fish.Count == 1 && e.SaleTotal() == 0, "favorite");
        p.bag[2] = 10;
        for (int i = 0; i < 10; i++)
        {
            int m = fish.mutation;
            e.Mutate(0, true);
            Check(fish.mutation >= 0 && fish.mutation != m &&
                  Math.Abs(fish.kg - fish.normalKg * Mass[fish.mutation]) <= .0501, "mutation replaces");
        }
        e.Upgrade(0);
        e.Equip(1);
        Check(p.rods[1].upgrades[0] == 0 && p.rods[0].upgrades[0] == 1, "upgrade isolation");
        p.bag[7] = 1;
        float kg = e.Stats().kg;
        e.Use(7);
        Check(e.Stats().kg > kg, "tonic");
        e.Tick(Items[7].minutes * 60);
        Check(e.Stats().kg == kg, "expiry");
        for (int w = 1; w < Worlds.Length; w++)
        {
            p.bag[0] = 1;
            e.Travel(w);
            Check(p.world == w && p.unlocked == w && p.bag[0] == 0, "travel");
            if (w == 3) e.BuyAuto();
        }
        Check(p.autoOwned, "auto reel");
        var options = new JsonSerializerOptions { IncludeFields = true };
        var load = JsonSerializer.Deserialize<Profile>(JsonSerializer.Serialize(p, options), options);
        var reloaded = new Economy(load, 1);
        Check(load.fish.Single().favorite && load.world == p.world && load.bag[7] == 0, "JSON roundtrip");
        reloaded.Rebirth();
        Check(load.rebirths == 1 && load.world == 0 && load.rod == Heirloom && load.album[fish.species] == 1, "rebirth");
        Check(load.rods[Heirloom].second >= 0 && load.rods[Heirloom + 1].second >= 0 && load.bag[10] > 0, "inheritance");
    }


    static void Samples()
    {
        const int trials = 2000000;
        var e = new Economy(new Profile(), 21);
        e.BeginCast();
        int[] tiers = new int[Rarities.Length], bins = new int[4], mutations = new int[Mass.Length];
        for (int i = 0; i < trials; i++)
        {
            Catch f = e.Spawn(60, 60);
            Species s = Fish[f.species];
            tiers[s.rarity]++;
            if (f.mutation >= 0) mutations[f.mutation]++;
            float ratio = (f.normalKg - s.min) / (s.max - s.min);
            bins[Math.Max(0, Math.Min(3, (int)(ratio * 4)))]++;
        }
        foreach (var values in new[] { tiers, bins, mutations })
        {
            Console.WriteLine(string.Join(" ", values));
            for (int i = 1; i < values.Length; i++)
                Check(values[i] < values[i - 1] && values[i] > 0, "expected descending frequencies");
        }
    }

    static void EventsAndRecovery()
    {
        var old = new Profile {
            bag = new int[] {1, 2}, album = new int[] { 9 },
            rods = new[] { new RodState { upgrades = new[] { 1 } } },
            timers = Array.Empty<float>(), achieved = new[] { true }
        };
        var migrated = new Economy(old, 114);
        Check(old.bag.Length == Items.Length && old.bag[1] == 2 && old.achieved[0], "save migration");
        Check(old.rods[0].upgrades[0] == 1 && old.rods[0].upgrades.Length == 3 && old.album[0] == 9, "array growth");
        migrated.Tick(DaySeconds * 3 + EventStart[2]);
        Check(old.day == 3 && migrated.Event == 2, "calendar");
        for (int w = 0; w < Worlds.Length; w++)
        {
            for (int k = 0; k < Events.Length; k++)
            {
                var p = new Profile { world = w, unlocked = w, clock = EventStart[k] };
                var e = new Economy(p, w * 5 + k);
                Check(e.Event == k && e.EventLeft == EventEnd[k] - EventStart[k], "event activation");
                e.BeginCast();
                var catchList = new List<Catch>();
                int wanted = SpeciesId(w, 31 + k);
                for (int i = 0; i < 25000; i++)
                {
                    var f = e.Spawn(8, 24);
                    if (f.species == wanted) { catchList.Add(f); break; }
                }
                Check(catchList.Count == 1, "scheduled species");
                e.Land(catchList);
                Check(p.rods[FestivalRod + k].owned && p.album[wanted] == 1, "event rod");
                Check(!p.rods[Heirloom].owned, "no early inheritance");
                e.Tick(e.EventLeft);
                Check(e.Event == -1, "event expiry");
            }
        }
        var empty = new Profile { coins = 0 };
        var game = new Economy(empty, 593);
        game.Equip(1);
        game.Buy(10);
        game.Upgrade(1);
        game.Travel(2);
        game.Enchant(false);
        game.BuyFish(0);
        Check(empty.coins == 0 && empty.fish.Count == 0 && empty.world == 0 && !empty.rods[1].owned, "insufficient funds");
        empty.coins = 5000;
        game.BuyFish(0);
        game.Sell();
        Check(empty.coins < 5000 && empty.caught == 0 && empty.album.Sum() == 0, "resale");
        empty.rod = 0;
        empty.rods[0].first = 0;
        game.Equip(1);
        Check(game.Stats().sale == 1 && game.RodStats(0).sale > 1, "charm isolation");
    }

    // Sample the position at encounter, since swimmers turn at the edges of the screen.
    // Model deliberate mouse sweeps, including the time to spot and reach each fish.
    static float Cast(Economy e, Random rng, int strategy, out int seen, out int retained)
    {
        Stats s = e.BeginCast();
        int power = rng.NextDouble() < .58 ? 2 : 1;
        float depth = s.depth * power, range = s.range * power;
        float pixels = depth * 14, velocity = 52 + MathF.Sqrt(depth) * 7;
        seen = Math.Clamp((int)MathF.Round(19 + depth * .46f), 24, 52);
        var pool = new List<(Catch fish, float y, float x)>();
        for (int i = 0; i < seen + 3; i++)
        {
            bool loot = i >= seen;
            float m = (float)(loot ? .2 + rng.NextDouble() * .74 : (i + rng.NextDouble()) / seen) * depth;
            var f = e.Spawn(m, range, loot);
            if (f == null) continue;
            if (f.item == 0 && e.p.dryCasts >= TicketPity) m = depth * .995f;
            pool.Add((f, Math.Max(21, m * 14), (float)(26 + 428 * rng.NextDouble())));
        }
        pool.Sort((a,b) => b.y.CompareTo(a.y));
        float totalWeight = 0, x = pool[0].x, y = pixels, age = 0;
        int fish = 0;
        var keep = new List<Catch>();
        // Aiming loosely at one of the next visible targets. Skilled play skips cheap species.
        foreach (var t in pool)
        {
            if (totalWeight + t.fish.kg > s.kg + .001f) continue;
            if (strategy == 2 && t.fish.IsFish && t.y > pixels * .3 && Fish[t.fish.species].rarity < 2 && t.fish.mutation < 0) continue;
            float available = (y - t.y + 12) / (.64f * velocity);
            float sweep = Math.Max(0, Math.Abs(t.x - x) - 16) / 515;
            float reaction = keep.Count == 0 ? 0 : (float)(.22 + rng.NextDouble() * .28);
            if (available < reaction + sweep || rng.NextDouble() < .14) continue;
            age += (y - t.y) / (.64f * velocity);
            y = t.y;
            x = t.x;
            keep.Add(t.fish);
            if (t.fish.IsFish) fish++;
            totalWeight += t.fish.kg;
            if (fish == s.slots || totalWeight + .05f >= s.kg || keep.Count == s.slots + 3) break;
        }
        bool fast = fish == s.slots || totalWeight + .05f >= s.kg || keep.Count == s.slots + 3;
        age += y / ((fast ? 1.28f : .64f) * velocity);
        float difficulty = .5f * (fish / (float)s.slots + totalWeight / s.kg);
        float rate = (float)(1.6 + rng.NextDouble() * 1.5);
        float reel = rate * .157f * (1.12f + s.ease - .32f * difficulty) - .043f;
        float duration = fish == 0 ? 0 : Math.Min(.84f / reel, 4.5f);
        int lost = (int)Math.Floor(fish * .5 * (1 - Math.Min(1, duration * reel / .84f)));
        while (lost-- > 0)
        {
            int j;
            do j = rng.Next(keep.Count); while (!keep[j].IsFish);
            keep.RemoveAt(j);
            fish--;
        }
        retained = fish;
        e.Land(keep);
        // Two flights, charge, descent, ascent, reel, reset and average walk/trade allowance.
        return 2 * (.76f + range * .004f) + .82f + pixels / velocity + age + duration + 3.2f;
    }

    static void Journeys(int seeds, int strategy)
    {
        var times = new List<double>[Worlds.Length - 1];
        var casts = new int[times.Length];
        var minutes = new double[times.Length];
        var schools = new int[times.Length];
        var catches = new int[times.Length];
        for (int w = 0; w < times.Length; w++) times[w] = new List<double>();
        for (int seed = 0; seed < seeds; seed++)
        {
            var p = new Profile();
            var e = new Economy(p, seed + 1234);
            var rng = new Random(seed);
            for (int w = 0; w < times.Length; w++)
            {
                double elapsed = 0;
                for (int cast = 0; ; cast++)
                {
                    if (cast > 1200) throw new Exception($"progress stalled on world {w}");
                    if (p.rod != w + 1 && p.coins >= Rods[w + 1].price)
                    {
                        e.Equip(w + 1);
                    }
                    if (strategy != 1)
                    {
                        if (p.rod == w + 1 && cast % 6 == 1 && cast < 30)
                        {
                            int axis = (cast / 6) % 3;
                            if (p.coins >= e.UpgradeCost(axis)) e.Upgrade(axis);
                        }
                        if (cast % 8 == 0)
                            foreach (int i in new[]{5,6,7,8,9,13,14,15})
                                if (p.timers[i] < 1 && p.bag[i] > 0 && rng.NextDouble() < .32) e.Use(i);
                    }
                    float dt = Cast(e, rng, strategy, out int seen, out int retained);
                    casts[w]++;
                    minutes[w] += dt;
                    schools[w] += seen;
                    catches[w] += retained;
                    e.Tick(dt);
                    elapsed += dt;
                    if ((cast + 1) % 8 == 0 || p.coins + e.SaleTotal() >= Fares[w + 1]) e.Sell();
                    if (p.coins >= Fares[w + 1] && p.bag[0] > 0)
                    {
                        e.Travel(w + 1);
                        Check(p.world == w + 1 && p.coins >= 0, "route");
                        times[w].Add(elapsed / 60);
                        break;
                    }
                }
            }
        }
        Console.WriteLine($"Strategy {strategy}, {seeds} journeys. Minutes to unlock, p10, median, p90");
        for (int i = 0; i < times.Length; i++)
        {
            var t = times[i];
            t.Sort();
            Console.WriteLine($"W{i + 2}  {t[seeds / 10]:0.0}  {t[seeds / 2]:0.0}  {t[seeds * 9 / 10]:0.0}   cast {minutes[i] / casts[i]:0.0}s   seen {(double)schools[i]/casts[i]:0.0}   caught {(double)catches[i]/casts[i]:0.0}");
        }
    }
}
