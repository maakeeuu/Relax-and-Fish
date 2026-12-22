using System;
using static Relax.Book;

namespace Relax
{
    public sealed partial class Economy
    {
        const string Short = "Не хватает монет";
        const string Locked = "Нужен следующий мир";

        public int Price(Catch f)
        {
            if (!f.IsFish) return 0;
            Species data = Fish[f.species];
            double basePrice = BasePrice[data.rarity] * Market[f.origin];
            double size = PriceBySize(f.kg, data.max);
            double premium = f.mutation < 0 ? 1 : Multiplier[f.mutation];
            return Math.Max(1, Round(basePrice * size * premium * f.sale));
        }

        public long SaleTotal()
        {
            long sum = 0;
            foreach (Catch f in p.fish) if (!f.favorite) sum += Price(f);
            return sum;
        }

        public string Sell(int index = -1)
        {
            if (index >= p.fish.Count) return "Рыбы в садке уже нет";
            if (index >= 0 && p.fish[index].favorite) return "Сначала снимите отметку";
            long sum = index < 0 ? SaleTotal() : Price(p.fish[index]);
            if (sum == 0) return "Для продажи ничего нет";
            if (index >= 0) p.fish.RemoveAt(index);
            else p.fish.RemoveAll(f => !f.favorite);
            p.coins += sum;
            p.earned += sum;
            return Award("Выручка  +" + sum);
        }

        public Catch Stock(int index)
        {
            int col = (p.day + index) % 3 + index * 3;
            int id = SpeciesId(p.world, col);
            Species data = Fish[id];
            float kg = Kg((data.min + data.max) / 2);
            return new Catch { species = id, origin = p.world, kg = kg, normalKg = kg };
        }

        public string BuyFish(int index)
        {
            if (index < 0 || index > 2) return "Рыбы нет в продаже";
            Catch f = Stock(index);
            int price = Price(f) * 2;
            if (p.coins < price) return Short;
            p.coins -= price;
            p.fish.Add(f);
            return Fish[f.species].name + " в садке";
        }

        public string Buy(int item)
        {
            if (item < 0 || item >= Items.Length || Items[item].price <= 0) return "Нет в продаже";
            Item data = Items[item];
            if (data.world > p.unlocked) return Locked;
            if (p.coins < data.price) return Short;
            bool bait = item >= 10 && item <= 12;
            p.coins -= data.price;
            p.bag[item] += bait ? BaitPack : 1;
            return data.name + (bait ? "  ×3" : "");
        }

        public string Equip(int rod)
        {
            if (rod < 0 || rod >= Rods.Length) return "Удочки нет в продаже";
            Rod r = Rods[rod];
            if (!p.rods[rod].owned)
            {
                if (r.price < 0) return r.description;
                if (p.unlocked < r.world) return Locked;
                if (p.coins < r.price) return Short;
                p.coins -= r.price;
                p.rods[rod].owned = true;
            }
            p.rod = rod;
            return Award("В руках · " + r.name);
        }

        // Even a full set of cursed rods must leave a route to a ticket.
        public string Replace()
        {
            Stats old = RodStats(0);
            if (!old.locked && !old.noLoot) return "Старая удочка исправна";
            if (p.coins < ReplacementFee) return Short;
            p.coins -= ReplacementFee;
            p.rods[0] = new RodState { owned = true };
            p.rod = 0;
            return "Взята другая старая удочка";
        }

        public int UpgradeCost(int axis)
        {
            int tier = p.rods[p.rod].upgrades[axis];
            if (tier >= MaxUpgrade) return 0;
            int price = Rods[p.rod].price;
            if (price < 0) price = Rods[Math.Min(p.unlocked + 1, Worlds.Length)].price;
            return Round(UpgradePrice(price, tier));
        }

        public string Upgrade(int axis)
        {
            if (axis < 0 || axis >= Upgrades.Length) return "Неизвестный параметр";
            int cost = UpgradeCost(axis);
            if (cost == 0) return "Достигнут предел";
            if (p.coins < cost) return Short;
            p.coins -= cost;
            int tier = ++p.rods[p.rod].upgrades[axis];
            return Award(Upgrades[axis] + "  +" + Round(tier * UpgradeStep * 100) + "%");
        }

        public string BuyAuto()
        {
            if (p.autoOwned) return "Катушка уже куплена";
            if (p.world != ReelWorld) return "Катушку продают в Заливе фонарей";
            if (p.coins < AutoPrice) return Short;
            p.coins -= AutoPrice;
            p.autoOwned = true;
            return Award("Автоматическая катушка куплена");
        }

        public string Travel(int world)
        {
            if (world < 0 || world >= Worlds.Length || world > p.unlocked + 1) return "Сначала откройте предыдущий мир";
            if (world > p.unlocked)
            {
                if (p.bag[0] == 0) return "Найдите билет в воде";
                if (p.coins < Fares[world]) return Short;
                p.coins -= Fares[world];
                p.bag[0]--;
                p.dryCasts = 0;
                p.unlocked = world;
            }
            p.world = world;
            return Award(Worlds[world]);
        }

        public string Rebirth()
        {
            if (p.unlocked < Worlds.Length - 1) return "Сначала откройте все миры";
            p.rebirths++;
            p.coins = InitialCoins;
            p.fish.Clear();
            p.autoOwned = false;
            p.dryCasts = p.rod = p.unlocked = p.world = 0;
            p.bait = -1;
            p.bag = new int[Items.Length];
            p.timers = new float[Items.Length];
            for (int i = 0; i < p.rods.Length; i++)
                p.rods[i] = new RodState { owned = i == 0 };
            for (int i = 0; i < FamilyFirst.Length; i++)
            {
                p.rods[Heirloom + i] = new RodState { owned = true, first = FamilyFirst[i], second = FamilySecond[i] };
            }
            p.rod = Heirloom;
            foreach (int i in LevelRewards) p.bag[i] = 2;
            foreach (int i in BaitItems) p.bag[i] = BaitPack * 3;
            return Award("Новый круг  " + p.rebirths);
        }
    }
}
