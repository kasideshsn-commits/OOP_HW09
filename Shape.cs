using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.RegularExpressions;

namespace HelloWorld
{
	public class Program
	{
		public static void Main(string[] args)
		{
			var c = new Circle("Circle", 5);
      var cy = new Cylinder("Cylinder", 2, 4);
      var r = new Rectangle("Rectangle", 5, 3);
      var p = new Polygon("Polygon", 2, 3, 4);
      
      c.PrintInfo();
      cy.PrintInfo();
      r.PrintInfo();
      p.PrintInfo();

		}
	}
}

public abstract class Shape
{
  
  protected string name;
  
  
  public Shape(string name){
    this.name = name;
    
  }
  
  
  public  abstract double  Area();
  public abstract void PrintInfo();
  
  
}
class Circle:Shape
{
  protected double radius;
  
  public Circle(string name , double radius):base(name)
  {
    this.radius =radius;
  }
  
  public override double Area()
  {
    return Math.PI * radius * radius;
  }
  public override void PrintInfo()
  {
    	Console.WriteLine($"Shepe name :{name}");
    	Console.WriteLine($"radius :{radius}");
    	Console.WriteLine($"Area :{Area()}");
  }
  
}

class Cylinder:Circle
{
  protected double length;
  
  public Cylinder(string name ,double radius,double length):base(name,radius)
  {
    this.length = length;
  }
  
  public double Volume()
  {
    return Area() * length;
  }
  
  public override void PrintInfo()
  {
      base.PrintInfo();
    	Console.WriteLine($"length :{length}");
    	Console.WriteLine($"Volume :{Volume()}");
  }
  
}
class Rectangle:Shape
{
  protected double width;
  protected double height;
  
  
  public Rectangle(string name,double width,double height):base(name)
  {
    this.width = width;
    this.height = height;
  }
  
  public override double Area()
  {
    return width * height;
    
  }
  public override void PrintInfo()
  {
    Console.WriteLine($"Shape :{name}");
    Console.WriteLine($"width :{width}");
    Console.WriteLine($"height :{height}");
    Console.WriteLine($"Area :{Area()}");
    
  }
  
}
class Polygon:Rectangle
{
  
  protected int n;
  
  public Polygon(string name,double width,double height,int n):base(name,width,height)
  {
    this.n = n;
  }
  public double Volume()
  {
    return Area()*n;
  }
  public override void PrintInfo()
  {
    base.PrintInfo();
    Console.WriteLine($"N :{n}");
    Console.WriteLine($"Volume :{Volume()}");
  }  
  
}