import javax.xml.parsers.*;
import org.w3c.dom.*;
import java.io.File;

// DOM: load the WHOLE document into a tree in memory, then walk it (random access)
public class DomParse {
    public static void main(String[] args) throws Exception {
        DocumentBuilder builder = DocumentBuilderFactory.newInstance().newDocumentBuilder();
        Document doc = builder.parse(new File("students-xsd.xml"));
        NodeList list = doc.getElementsByTagName("student");
        System.out.println("Root: " + doc.getDocumentElement().getNodeName() + ", students: " + list.getLength());
        for (int i = 0; i < list.getLength(); i++) {
            Element s = (Element) list.item(i);
            String name = s.getElementsByTagName("name").item(0).getTextContent();
            String cgpa = s.getElementsByTagName("cgpa").item(0).getTextContent();
            int skills = s.getElementsByTagName("skill").getLength();
            System.out.printf("%s  %-12s cgpa=%s  skills=%d%n", s.getAttribute("id"), name, cgpa, skills);
        }
    }
}
