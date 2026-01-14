#include <iostream>
#include <string>
using namespace std;


enum class Color {
    BLACK, WHITE, GREY, BROWN, DARK_BROWN,
    BLACK_STRIPES, WHITE_STRIPES
};

enum class Size {
    SMALL, MEDIUM, LARGE, HUGE
};


class Animal {
protected:
    Color color;
    Size size;

public:
    Animal(Color c, Size s) : color(c), size(s) {}
    virtual void sound() = 0;
    virtual void eat() = 0;
    virtual ~Animal() {}
};


class Mammalia : public Animal {
protected:
    int number_babies;

public:
    Mammalia(Color c, Size s, int n)
        : Animal(c, s), number_babies(n) {}

    void sound() override {
        cout << "goof\n";
    }

    void eat() override {
        cout << "eat carrot\n";
    }

    void run() {
        cout << "mammalia is run\n";
    }
};


class Dog : public Mammalia {
protected:
    bool fierce;

public:
    Dog(Color c, Size s, int n, bool f)
        : Mammalia(c, s, n), fierce(f) {}

    void sound() override {
        cout << "bark!!\n";
    }

    void eat() override {
        cout << "dog is meal\n";
    }

    void bark() {
        cout << "dog bark\n";
    }

    void bite() {
        cout << "dog bite\n";
    }
};


class ThaiRidgeBack : public Dog {
public:
    ThaiRidgeBack(Color c, Size s, int n, bool f)
        : Dog(c, s, n, f) {}

    void sound() override {
        cout << "boon\n";
    }

    void eat() override {
        cout << "eat pizza\n";
    }
};


class Aves : public Animal {
public:
    Aves(Color c, Size s) : Animal(c, s) {}

    void fly() {
        cout << "fly!!!\n";
    }

    void sound() override {
        cout << "bin\n";
    }

    void eat() override {
        cout << "fish\n";
    }
};


class Bird : public Aves {
protected:
    string egg;

public:
    Bird(Color c, Size s, string e)
        : Aves(c, s), egg(e) {}
};


int main() {
    Mammalia m(Color::BLACK, Size::LARGE, 3);
    m.sound();
    m.eat();
    m.run();

    Dog d(Color::BROWN, Size::MEDIUM, 2, true);
    d.bark();
    d.bite();

    Aves a(Color::BLACK_STRIPES, Size::SMALL);
    a.fly();

    Bird b(Color::DARK_BROWN, Size::SMALL, "bird");
    b.fly();

    return 0;
}
