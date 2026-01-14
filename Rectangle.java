public class Rectangle extends  Shape {

    protected  double width;
    protected  double height;

    public Rectangle(String name,double width,double height){
        super(name);
        this.width = width;
        this.height = height;
    }


    @Override
    public double area() {
        return width * height;
    }

    @Override
    public void printInfo() {
        System.out.println(name);
        System.out.println("height : "+height);
        System.out.println("width : "+width);
        System.out.println("Area :"+area());

    }
}
