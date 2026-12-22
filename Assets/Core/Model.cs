using System;
using System.Collections.Generic;

namespace Relax
{
    [Serializable]
    public partial class Profile
    {
        public int world, unlocked, rod, rebirths, level = 1, xp, bait = -1;
        public long coins = Book.InitialCoins, earned;
        public int casts, caught, mutations, eventFish, enchanted, dryCasts, day;
        public float clock;
        public bool autoOwned;
        public RodState[] rods;
        public int[] bag;
        public float[] timers;
        public bool[] achieved;
        public int[] album;
        public float[] record;
        // Zero covers records caught before mutation history was saved.
        public int[] recordDye;
        public List<Catch> fish = new List<Catch>();
    }

    [Serializable]
    public sealed class RodState
    {
        public bool owned;
        public int[] upgrades = new int[3];
        public int first = -1, second = -1;
    }

    [Serializable]
    public sealed class Catch
    {
        public int species = -1, item = -1, mutation = -1, origin;
        public float kg, normalKg, sale = 1f;
        public bool favorite;
        public bool IsFish => species >= 0;
    }

    [Serializable]
    public struct Stats
    {
        public float range, depth, kg, luck, ease, sale, xp;
        public int slots;
        public bool noLoot, locked;
    }

    public sealed class Species
    {
        public string name, description;
        public float min, max;
        public int rarity, row, col, eventId = -1;
    }

    public sealed class Rod
    {
        public string name, description;
        public int world, price, slots;
        public float kg, range, depth, luck, ease;
    }

    public sealed class Item
    {
        public string name, description;
        public int icon, rarity, minutes, price, world;
        public float luck, sale, xp, kg, slots;
    }

    public sealed class Charm
    {
        public string name, description;
        public int rarity;
        public float luck, sale, xp, kg, slots;
        public bool noLoot, locked, exclusive;
    }

    public sealed class Goal
    {
        public string name, description;
        public int reward;
        public Func<Profile, bool> test;
    }
}
