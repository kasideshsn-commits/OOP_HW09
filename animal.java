enum Color{
    BLACK, WHITE, GREY, BROWN, DARK_BROWN,
    BLACK_STRIPES, WHITE_STRIPES
}
enum Size{
    SMALL ,MEDIUM,LARGE,HUGE
}


abstract class Animal{
    protected Color color;
    protected Size size ;

    public Animal(Color color,Size size){
        this.color = color;
        this.size = size;
    }

    public abstract void sound();

    public abstract  void eat();

}
class Mammalia extends Animal{

    protected int number_babies;
    public Mammalia(Color color,Size size,int number_Babies){
        super(color,size);
        this.number_babies = number_Babies;
    }
    @Override
    public void sound() {
        System.out.println("goof");
    }

    @Override
    public void eat() {
        System.out.println("eat carot");
    }
    public void run(){
        System.out.println("mammalia is run");
    }
}
class Dog extends Mammalia{
    protected boolean fierce;


    public Dog(Color color, Size size,int number_Babies ,boolean fierce) {
        super(color, size,number_Babies);
        this.fierce = fierce;

    }

    @Override
    public void sound() {
        System.out.println("bark!!");;
    }
    @Override
    public  void eat(){
        System.out.println("dog is meal");
    }
    public void bark(){
        System.out.println("dog Brak");
    }
    public void bite(){
        System.out.println("dog bite");
    }
}
class ThaiRidgeBack extends Dog{
    protected String origin;

    public ThaiRidgeBack(Color color, Size size, int number_Babies, boolean fierce) {
        super(color, size, number_Babies, fierce);

    }

    @Override
    public void sound() {
        System.out.println("boon");
    }

    @Override
    public void eat() {
        System.out.println("eat pizza");
    }
}
class Aves extends Animal{


    public Aves(Color color, Size size) {
        super(color, size);
    }

    public void fly(){
        System.out.println("fly!!!");
    }
    @Override
    public void sound() {
        System.out.println("bin");
    }

    @Override
    public void eat() {
        System.out.println("fish");
    }
}
class Bird extends Aves{
    protected String egg;

    public Bird(Color color, Size size,String egg) {
        super(color, size);
        this.egg = egg;
    }

}
class HummingBird extends Bird{

    public HummingBird(Color color, Size size, String egg) {
        super(color, size, egg);
    }
}

class Osteicthyes extends Animal{

    public Osteicthyes(Color color,Size size){
        super(color,size);
    }
    @Override
    public void sound() {
        System.out.println("joom");
    }

    @Override
    public void eat() {
        System.out.println("eat egg");

    }
    public void swimming(){
        System.out.println("swimming !!");
    }
}
class Fish extends Osteicthyes{
    protected  String waterGroup;

    public Fish(Color color ,Size size ,String waterGroup){
        super(color, size );
        this.waterGroup = waterGroup;
    }
}
class AngelFish extends Fish{
    protected String location;
    public AngelFish(Color color, Size size, String waterGroup,String location) {
        super(color, size, waterGroup);
        this.location = location;
    }
}



public class Main{
    public static void main(String[]arge){
        var m = new Mammalia(Color.BLACK,Size.LARGE,3);
        m.sound();
        m.eat();
        m.run();
        var d = new Dog(Color.BROWN,Size.MEDIUM,2,true);
        d.bark();
        d.bite();
        var a = new Aves(Color.BLACK_STRIPES,Size.SMALL);
        a.fly();

        var b = new Bird(Color.DARK_BROWN,Size.SMALL,"bird");
        b.fly();


    }
}