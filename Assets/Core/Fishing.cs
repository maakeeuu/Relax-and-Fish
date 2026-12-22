using System;
using System.Collections.Generic;
using static Relax.Book;

namespace Relax
{
    public sealed partial class Economy
    {
        Stats cast;
        int bait, festival, rolls;
        bool active, ticketOffered;

        public Stats BeginCast()
        {
            cast = Stats();
            bait = p.bait;
            if (bait >= 0 && --p.bag[bait] <= 0) p.bait = -1;
            festival = Event;
            rolls = 0;
            ticketOffered = false;
            active = true;
            return cast;
        }

        // The entire school and all loot were rolled before the hook left the pier.
        internal void ResumeCast(Stats frozen)
        {
            cast = frozen;
            active = true;
        }

        public Catch Spawn(float depth, float range, bool loot = false)
        {
            if (!active) throw new InvalidOperationException("Call BeginCast before spawning.");
            depth = Math.Max(0, depth);
            range = Math.Max(0, range);
            float quality = Quality(cast.luck, depth, range);
            if (loot) return RollLoot(quality);

            float ratio = RarityRatio(cast.luck, depth, range);
            int rarity = DrawTier(ratio, PerRarity.Length, PerRarity);
            int col = RarityStart[rarity] + rng.Next(PerRarity[rarity]);
            if (festival >= 0 && EventRarity[festival] == rarity && rng.NextDouble() < SeasonalFishShare)
                col = 31 + festival;
            int id = SpeciesId(p.world, col);
            Species data = Fish[id];
            float normal = DrawMass(data);
            var f = new Catch { species = id, origin = p.world, normalKg = normal, kg = normal, sale = cast.sale };
            if (rng.NextDouble() < NaturalMutation(quality)) SetMutation(f, Mutation(NaturalMutationRatio(quality)));
            return f;
        }

        // The last possible weight must still be rarer than the previous one after rounding.
        float DrawMass(Species data)
        {
            int n = Round((data.max - data.min) * 10) + 1;
            int rank = rng.Next(n * (n + 1) / 2) + 1;
            int row = (int)Math.Ceiling((Math.Sqrt(8.0 * rank + 1) - 1) * .5);
            return Kg(data.min + (n - row) * .1f);
        }

        int Mutation(double step) => DrawTier(step, Mass.Length, null);

        // Sample a finite geometric distribution without rolling excess probability into the final tier.
        int DrawTier(double ratio, int count, int[] population)
        {
            double total = 0;
            for (int i = count - 1; i >= 0; i--)
                total = total * ratio + (population == null ? 1 : population[i]);
            double pick = total * rng.NextDouble();
            for (int i = 0; i < count - 1; i++)
            {
                pick -= population == null ? 1 : population[i];
                if (pick < 0) return i;
                pick /= ratio;
            }
            return count - 1;
        }

        static void SetMutation(Catch f, int id)
        {
            f.mutation = id;
            f.kg = Kg(f.normalKg * Mass[id]);
        }

        Catch RollLoot(float quality)
        {
            if (cast.noLoot) return null;
            bool extra = rolls++ > 0;
            if (extra && rng.NextDouble() > ExtraItemChance(quality, bait)) return null;
            if (!ticketOffered && p.unlocked + 1 < Worlds.Length && p.bag[0] == 0 &&
                (p.dryCasts >= TicketPity || rng.NextDouble() < TicketChance(quality, bait)))
            {
                ticketOffered = true;
                return new Catch { item = 0, origin = p.world };
            }
            if (festival >= 0 && rng.NextDouble() < SeasonalPotionChance(quality, bait))
                return new Catch { item = 13 + festival, origin = p.world };

            float sum = 0;
            for (int i = 0; i < LootItems.Length; i++) sum += LootWeight(i, bait, quality);
            double pick = sum * rng.NextDouble();
            int k = 0;
            while (k < LootItems.Length - 1 && (pick -= LootWeight(k, bait, quality)) > 0) k++;
            return new Catch { item = LootItems[k], origin = p.world };
        }

        public int LastXp { get; private set; }
        public int LastRod { get; private set; } = -1;
        public string Land(List<Catch> caught)
        {
            if (!active) return "";
            active = false;
            int xp = 0, count = 0, goods = 0, rod = -1;
            p.casts++;
            foreach (Catch f in caught)
            {
                if (f == null) continue;
                if (!f.IsFish)
                {
                    if (f.item < 0 || f.item >= Items.Length || cast.noLoot) continue;
                    p.bag[f.item]++;
                    goods++;
                    continue;
                }
                Species data = Fish[f.species];
                p.caught++;
                count++;
                p.fish.Add(f);
                p.album[f.species]++;
                if(f.kg>p.record[f.species] || f.kg==p.record[f.species] && f.mutation+1>p.recordDye[f.species]){
                    p.record[f.species]=f.kg;
                    p.recordDye[f.species]=f.mutation+1;
                }
                if (f.mutation >= 0) p.mutations++;
                if (data.eventId >= 0)
                {
                    p.eventFish++;
                    int prize = FestivalRod + data.eventId;
                    if (!p.rods[prize].owned)
                    {
                        rod = prize;
                        p.rods[prize].owned = true;
                    }
                }
                xp += Math.Max(1, Round(BaseXp[data.rarity] * cast.xp * (f.mutation >= 0 ? MutantXP : 1)));
            }
            if (p.bag[0] > 0) p.dryCasts = 0;
            else if (!cast.noLoot) p.dryCasts = Math.Min(TicketPity, p.dryCasts + 1);

            LastXp = xp;
            LastRod = rod;
            int oldLevel = p.level;
            p.xp += xp;
            while (p.xp >= XpNeed)
            {
                p.xp -= XpNeed;
                p.level++;
                p.bag[LevelRewards[(p.level - 2) % LevelRewards.Length]]++;
            }
            string text = "Рыба ×" + count + "   +" + xp + " XP";
            if (goods > 0) text += "   Находки ×" + goods;
            if (oldLevel < p.level) text += "   Ур. " + p.level;
            if (rod >= 0) text += "   " + Rods[rod].name;
            return Award(text);
        }
    }
}
