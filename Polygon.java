public class Polygon extends Rectangle{

    protected  int n;
    public Polygon(String name, double width, double height,int n) {
        super(name, width, height);
        this.n = n;
    }
    public double volume(){
        return area() * n;
    }

    @Override
    public void printInfo() {
        super.printInfo();
        System.out.println(name);
        System.out.println("width :"+width);
        System.out.println("height :"+height);
        System.out.println("N :"+n);
        System.out.println("volume :"+volume());

    }
}