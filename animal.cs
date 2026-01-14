using System;

enum Color {
    BLACK, WHITE, GREY, BROWN, DARK_BROWN,
    BLACK_STRIPES, WHITE_STRIPES
}

enum Size {
    SMALL, MEDIUM, LARGE, HUGE
}


abstract class Animal {
    protected Color color;
    protected Size size;

    public Animal(Color color, Size size) {
        this.color = color;
        this.size = size;
    }

    public abstract void Sound();
    public abstract void Eat();
}


class Mammalia : Animal {
    protected int numberBabies;

    public Mammalia(Color color, Size size, int numberBabies)
        : base(color, size) {
        this.numberBabies = numberBabies;
    }

    public override void Sound() {
        Console.WriteLine("goof");
    }

    public override void Eat() {
        Console.WriteLine("eat carrot");
    }

    public void Run() {
        Console.WriteLine("mammalia is run");
    }
}


class Dog : Mammalia {
    protected bool fierce;

    public Dog(Color color, Size size, int numberBabies, bool fierce)
        : base(color, size, numberBabies) {
        this.fierce = fierce;
    }

    public override void Sound() {
        Console.WriteLine("bark!!");
    }

    public override void Eat() {
        Console.WriteLine("dog is meal");
    }

    public void Bark() {
        Console.WriteLine("dog bark");
    }

    public void Bite() {
        Console.WriteLine("dog bite");
    }
}


class ThaiRidgeBack : Dog {
    public ThaiRidgeBack(Color color, Size size, int numberBabies, bool fierce)
        : base(color, size, numberBabies, fierce) {}

    public override void Sound() {
        Console.WriteLine("boon");
    }

    public override void Eat() {
        Console.WriteLine("eat pizza");
    }
}


class Aves : Animal {
    public Aves(Color color, Size size)
        : base(color, size) {}

    public void Fly() {
        Console.WriteLine("fly!!!");
    }

    public override void Sound() {
        Console.WriteLine("bin");
    }

    public override void Eat() {
        Console.WriteLine("fish");
    }
}


class Bird : Aves {
    protected string egg;

    public Bird(Color color, Size size, string egg)
        : base(color, size) {
        this.egg = egg;
    }
}

class Program {
    static void Main() {
        Mammalia m = new Mammalia(Color.BLACK, Size.LARGE, 3);
        m.Sound();
        m.Eat();
        m.Run();

        Dog d = new Dog(Color.BROWN, Size.MEDIUM, 2, true);
        d.Bark();
        d.Bite();

        Aves a = new Aves(Color.BLACK_STRIPES, Size.SMALL);
        a.Fly();

        Bird b = new Bird(Color.DARK_BROWN, Size.SMALL, "bird");
        b.Fly();
    }
}
