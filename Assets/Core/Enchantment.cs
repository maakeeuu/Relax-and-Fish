using System;
using static Relax.Book;

namespace Relax
{
    public sealed partial class Economy
    {
        public string Mutate(int fishIndex, bool great)
        {
            if (fishIndex < 0 || fishIndex >= p.fish.Count) return "Выберите рыбу из садка";
            int item = great ? 2 : 1;
            if (p.bag[item] < 1) return "В сумке нет свитка";
            p.bag[item]--;
            if (!great && rng.NextDouble() >= ScrollChance) return "Свиток истлел, рыба не изменилась";
            Catch f = p.fish[fishIndex];
            int old = f.mutation;
            int id;
            do id = Mutation(great ? GreaterMutationRatio : OrdinaryMutationRatio); while (id == old);
            SetMutation(f, id);
            p.mutations++;
            return Award(Mutations[id] + "   " + f.kg.ToString("0.#") + " кг");
        }

        public string Enchant(bool great)
        {
            if (p.world < 1) return "Стол чар есть со второго мира";
            RodState r = p.rods[p.rod];
            if (Stats().locked) return "Печать не даёт наложить новые чары";
            int stone = great ? 4 : 3;
            if (p.bag[stone] < 1) return "В сумке нет камня";
            p.bag[stone]--;
            p.enchanted++;
            if (!great)
                r.first = DrawCharm(r.second, r.first);
            else
            {
                if (r.first < 0 || r.second >= 0) r.first = DrawCharm(-1, r.first);
                r.second = DrawCharm(r.first, r.second);
            }
            return Award(Charms[r.first].name + (r.second < 0 ? "" : " · " + Charms[r.second].name));
        }

        static bool Compatible(Charm a, Charm b) =>
            a.luck * b.luck >= 0 && a.kg * b.kg >= 0 && a.xp * b.xp >= 0 &&
            !(a.locked && b.locked || a.noLoot && b.noLoot);

        int DrawCharm(int keep, int replace)
        {
            int chosen = -1;
            double sum = 0;
            for (int i = 0; i < Charms.Length; i++)
            {
                if (i == replace || i == keep) continue;
                Charm c = Charms[i];
                if (c.exclusive || keep >= 0 && !Compatible(c, Charms[keep])) continue;
                double weight = Math.Pow(RareCharmRatio, c.rarity);
                sum += weight;
                if (rng.NextDouble() * sum < weight) chosen = i;
            }
            return chosen;
        }
    }
}
