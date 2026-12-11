import javax.xml.transform.*;
import javax.xml.transform.stream.*;
import java.io.File;

// XSLT: transform students.xml + students.xsl  ->  students.html
public class XsltRun {
    public static void main(String[] args) throws Exception {
        TransformerFactory f = TransformerFactory.newInstance();
        Transformer t = f.newTransformer(new StreamSource(new File("students.xsl")));
        t.transform(new StreamSource(new File("students-xsd.xml")),
                    new StreamResult(new File("students.html")));
        System.out.println("students.html written");
    }
}
