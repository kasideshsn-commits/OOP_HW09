public class Cylinder extends Circle {

    protected double length;


    public Cylinder(String name, double radius,double length) {
        super(name, radius);
        this.length = length;
    }

    public double volume(){
        return area() * length;

    }

    @Override
    public void printInfo() {
        super.printInfo();
        System.out.println(name);
        System.out.println("length : "+length);
        System.out.println("volume"+volume());


    }
}
