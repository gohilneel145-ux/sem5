interface Shape {
double calculateArea();
}

class Rectangle implements Shape {
private final double length;
private final double width;

public Rectangle(double length, double width) {
this.length = length;
this.width = width;
}

@Override
public double calculateArea() {
return length * width;
}
}

class Circle implements Shape {
private final double radius;

public Circle(double radius) {
this.radius = radius;
}

@Override
public double calculateArea() {
return Math.PI * radius * radius;
}
}

class Triangle implements Shape {
private final double base;
private final double height;

public Triangle(double base, double height) {
this.base = base;
this.height = height;
}

@Override
public double calculateArea() {
return 0.5 * base * height;
}
}

public class ShapeDemo {
public static void main(String[] args) {
Shape rectangle = new Rectangle(10, 5);
Shape circle = new Circle(7);
Shape triangle = new Triangle(8, 6);

System.out.println("Rectangle area: " + rectangle.calculateArea());
System.out.println("Circle area: " + circle.calculateArea());
System.out.println("Triangle area: " + triangle.calculateArea());
}
}

