import java.beans.*;
import java.io.Serializable;

// A JavaBean: public class, public no-arg constructor, private fields, getters/setters, Serializable.
// 'cgpa' is a BOUND property: listeners are told when it changes.
public class StudentBean implements Serializable {
    private String name;
    private double cgpa;
    private boolean placed;                                         // boolean getter uses "is"
    private final PropertyChangeSupport pcs = new PropertyChangeSupport(this);

    public StudentBean() { }                                        // no-arg constructor

    public String getName() { return name; }
    public void setName(String name) { this.name = name; }

    public double getCgpa() { return cgpa; }
    public void setCgpa(double cgpa) {
        double old = this.cgpa;
        this.cgpa = cgpa;
        pcs.firePropertyChange("cgpa", old, cgpa);                   // notify listeners
    }

    public boolean isPlaced() { return placed; }
    public void setPlaced(boolean placed) { this.placed = placed; }

    public void addPropertyChangeListener(PropertyChangeListener l) { pcs.addPropertyChangeListener(l); }

    public static void main(String[] args) throws Exception {
        StudentBean s = new StudentBean();
        s.addPropertyChangeListener(e -> System.out.println("changed " + e.getPropertyName()
                + ": " + e.getOldValue() + " -> " + e.getNewValue()));
        s.setName("Riya"); s.setCgpa(8.9); s.setCgpa(9.1); s.setPlaced(true);
        System.out.println(s.getName() + ", cgpa " + s.getCgpa() + ", placed " + s.isPlaced());
        // Introspection: how tools (and JSP's <jsp:useBean>) discover properties
        for (PropertyDescriptor pd : Introspector.getBeanInfo(StudentBean.class, Object.class).getPropertyDescriptors())
            System.out.println("property: " + pd.getName() + " (" + pd.getPropertyType().getSimpleName() + ")");
    }
}
