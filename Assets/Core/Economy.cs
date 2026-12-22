using System;
using System.Collections.Generic;
using static Relax.Book;

namespace Relax
{
    public sealed partial class Economy
    {
        public readonly Profile p;
        readonly Random rng;
        public int XpNeed => Need(p.level);
        public int Event
        {
            get
            {
                for (int i = 0; i < EventStart.Length; i++)
                    if (p.clock >= EventStart[i] && p.clock < EventEnd[i]) return i;
                return -1;
            }
        }

        public float EventLeft => Event < 0 ? 0 : EventEnd[Event] - p.clock;

        public Economy(Profile save, int seed)
        {
            p = save ?? new Profile();
            rng = new Random(seed);
            Restore();
        }

        static int Clamp(int value, int min, int max) => Math.Max(min, Math.Min(value, max));
        static int Round(double n) => (int)Math.Round(n, MidpointRounding.AwayFromZero);
        static float Kg(float n) => Math.Max(1, Round(n * 10)) * .1f;
        static T[] Grow<T>(T[] data, int length)
        {
            if (data == null) return new T[length];
            if (data.Length < length) Array.Resize(ref data, length);
            return data;
        }

        void Restore()
        {
            p.level = Math.Max(1, p.level);
            p.coins = Math.Max(0, p.coins);
            p.unlocked = Clamp(p.unlocked, 0, Worlds.Length - 1);
            p.world = Clamp(p.world, 0, p.unlocked);
            p.rods = Grow(p.rods, Rods.Length);
            p.bag = Grow(p.bag, Items.Length);
            p.timers = Grow(p.timers, Items.Length);
            p.achieved = Grow(p.achieved, Goals.Length);
            p.album = Grow(p.album, Fish.Length);
            p.record = Grow(p.record, Fish.Length);
            p.recordDye = Grow(p.recordDye, Fish.Length);
            for (int i = 0; i < Rods.Length; i++)
            {
                RodState r = p.rods[i] ?? (p.rods[i] = new RodState());
                r.upgrades = Grow(r.upgrades, Upgrades.Length);
                for (int j = 0; j < Upgrades.Length; j++) r.upgrades[j] = Clamp(r.upgrades[j], 0, MaxUpgrade);
                if (r.first < 0 || r.first >= Charms.Length) r.first = -1;
                if (r.second < 0 || r.second >= Charms.Length) r.second = -1;
                if (r.first < 0 && r.second >= 0) { r.first = r.second; r.second = -1; }
            }
            p.rods[0].owned = true;
            if (p.rod < 0 || p.rod >= Rods.Length || !p.rods[p.rod].owned) p.rod = 0;
            if (p.bait < 10 || p.bait > 12 || p.bag[p.bait] < 1) p.bait = -1;
            if (p.fish == null) p.fish = new List<Catch>();
            p.fish.RemoveAll(f => f == null || !f.IsFish || f.species >= Fish.Length);
            foreach (Catch f in p.fish)
            {
                f.origin = Clamp(f.origin, 0, p.unlocked);
                if (f.mutation < -1 || f.mutation >= Mass.Length) f.mutation = -1;
                if (!(f.sale > 0)) f.sale = 1;
                if (!(f.normalKg > 0)) f.normalKg = Kg(f.kg / (f.mutation >= 0 ? Mass[f.mutation] : 1f));
            }
        }

        public void Tick(float dt)
        {
            if (!(dt > 0)) return;
            p.clock += dt;
            if (p.clock >= DaySeconds)
            {
                p.day += (int)(p.clock / DaySeconds);
                p.clock %= DaySeconds;
            }
            for (int i = 0; i < p.timers.Length; i++)
                if (p.timers[i] > 0) p.timers[i] = Math.Max(0, p.timers[i] - dt);
        }

        public Stats Stats() => RodStats(p.rod);

        public Stats RodStats(int id)
        {
            Rod r = Rods[id];
            RodState state = p.rods[id];
            float bonus = CircuitBonus(p.rebirths);
            var s = new Stats {
                range = r.range * (1f + UpgradeStep * state.upgrades[1]),
                depth = r.depth * (1f + UpgradeStep * state.upgrades[2]),
                luck = r.luck + bonus, ease = r.ease,
                sale = 1f + bonus, xp = 1f + bonus
            };
            float capacity = 1, weight = 1f + UpgradeStep * state.upgrades[0];
            for (int i = 0; i < Items.Length; i++)
            {
                if (p.timers[i] <= 0 && p.bait != i) continue;
                var item = Items[i];
                s.luck += item.luck;
                s.sale += item.sale;
                s.xp += item.xp;
                capacity += item.slots;
                weight += item.kg;
            }
            for (int slot = 0; slot < 2; slot++)
            {
                int index = slot == 0 ? state.first : state.second;
                if (index < 0) continue;
                Charm c = Charms[index];
                s.locked |= c.locked;
                s.noLoot |= c.noLoot;
                s.luck += c.luck;
                s.xp += c.xp;
                s.sale += c.sale;
                capacity += c.slots;
                weight += c.kg;
            }
            s.slots = Math.Max(1, Round(r.slots * capacity));
            s.kg = Kg(r.kg * Math.Max(.25f, weight));
            s.luck = Math.Max(.1f, s.luck);
            s.xp = Math.Max(.1f, s.xp);
            return s;
        }

        public string Use(int item)
        {
            if (item < 0 || item >= Items.Length || p.bag[item] <= 0) return "В сумке пусто";
            if (item >= 10 && item <= 12)
            {
                p.bait = item == p.bait ? -1 : item;
                return p.bait < 0 ? "Наживка снята" : Items[item].name;
            }
            Item data = Items[item];
            if (data.minutes <= 0) return data.description;
            p.bag[item]--;
            p.timers[item] += data.minutes * 60;
            return data.name + "  +" + data.minutes + " мин";
        }

        string Award(string message)
        {
            int won = 0;
            for (int i = 0; i < Goals.Length; i++)
            {
                Goal g = Goals[i];
                if (p.achieved[i] || !g.test(p)) continue;
                p.achieved[i] = true;
                p.bag[g.reward]++;
                if (++won == 1) message += " · " + g.name;
            }
            if (won > 1) message += "  +" + (won - 1);
            return message;
        }
    }
}
