import javax.xml.parsers.*;
import org.xml.sax.*;
import org.xml.sax.helpers.DefaultHandler;
import java.io.File;

// SAX: read the file as a STREAM of events (start tag, text, end tag); nothing kept in memory
public class SaxParse {
    public static void main(String[] args) throws Exception {
        SAXParser parser = SAXParserFactory.newInstance().newSAXParser();
        parser.parse(new File("students-xsd.xml"), new DefaultHandler() {
            StringBuilder text = new StringBuilder();
            int events = 0;
            double total = 0; int count = 0;

            public void startElement(String uri, String local, String qName, Attributes atts) {
                events++;
                if (qName.equals("student")) System.out.println("start student id=" + atts.getValue("id"));
                text.setLength(0);
            }
            public void characters(char[] ch, int start, int len) { text.append(ch, start, len); }
            public void endElement(String uri, String local, String qName) {
                events++;
                if (qName.equals("name")) System.out.println("  name: " + text.toString().trim());
                if (qName.equals("cgpa")) { total += Double.parseDouble(text.toString().trim()); count++; }
            }
            public void endDocument() {
                System.out.printf("element events: %d, average cgpa: %.2f%n", events, total / count);
            }
        });
    }
}
