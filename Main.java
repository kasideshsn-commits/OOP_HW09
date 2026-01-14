public class Main{
  public static void main(String[] args){
    var c = new Circle("Circle",5);
    var cy = new Cylinder("Cylinder",2,4);
    var r = new Rectangle("Reแtangle",5,3);
    var p = new Polygon("Polygon",2,3,4);


    c.printInfo();
    cy.printInfo();
    r.printInfo();
    p.printInfo();
  }
}