#include <iostream>
#include <cmath>
using namespace std;

class Shape{
  
  protected :
  string name;
  
  public :
  Shape(string name):name(name){}
  virtual double area()=0;
  virtual void printInfo()=0;
  
};
class Circle:public Shape{
  protected:
  double radius;
  
  public:
  Circle(string name,double radius):Shape(name),radius(radius){}
  
  double area() override{
    return M_PI * radius *radius;
  }
  void printInfo() override{
    cout<<"Shape name : "<<name<<"  radius : "<<radius<<"Area : "<<area()<<endl;
  }
  
};
class Cylinder:public Circle{
  
  protected:
  double length;
  
  public:
  Cylinder(string name,double radius,double length):Circle(name,radius),length(length){}
  
  double volume(){
    return area() * length;
  }
  void printInfo() override{
    Circle::printInfo();
    cout<<"length : "<<length<<"  volume : "<<volume()<<endl;
  }
  
};
class Rectangle:public Shape{
  
  
  protected:
  double width;
  double height;
  
  public:
  Rectangle(string name,double width,double height):Shape(name),width(width),height(height){}
  
  double area() override{
    return width * height;
  }
  void printInfo() override{
    
    cout<<" Shape : "<<name<<" width :"<<width<<" height : "<<height<<" Area : "<<area()<<endl;
  }
};
class Polygon:public Rectangle{
  
  protected:
  int n;
  
  public:
  Polygon(string name,double width,double height,int n):Rectangle(name,width,height),n(n){}
  
  double volume(){
    return area() * n;
    
  }
  void printInfo() override{
    Rectangle::printInfo();
    cout<<" N : "<<n<<" volume : "<<volume()<<endl;   
  }
  
  
  
};














int main() 
{
   
    Circle c("Circle", 5);
    Cylinder cy("Cylinder", 2, 4);
    Rectangle r("Rectangle", 5, 3);
    Polygon p("Polygon", 2, 3, 4);

    c.printInfo();
    cy.printInfo();
    r.printInfo();
    p.printInfo();

    return 0;
}

