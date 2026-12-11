import java.io.*;
import java.net.*;
import com.sun.net.httpserver.HttpServer;

// Java networking: InetAddress, URL, TCP sockets and UDP datagrams in one program
public class NetDemo {
    public static void main(String[] args) throws Exception {
        // 1. InetAddress: factory methods and instance methods
        InetAddress local = InetAddress.getByName("localhost");
        System.out.println("InetAddress   : " + local.getHostName() + " -> " + local.getHostAddress()
                + "  loopback=" + local.isLoopbackAddress());
        InetAddress ip = InetAddress.getByAddress(new byte[]{(byte) 192, (byte) 168, 1, 10});
        System.out.println("From bytes    : " + ip.getHostAddress() + "  siteLocal=" + ip.isSiteLocalAddress());

        // 2. URL: split a web address into its parts
        URL url = new URI("https://www.example.com:8443/students/list.php?branch=CSE&year=3#top").toURL();
        System.out.println("URL parts     : protocol=" + url.getProtocol() + " host=" + url.getHost()
                + " port=" + url.getPort() + " path=" + url.getPath() + " query=" + url.getQuery() + " ref=" + url.getRef());

        // 3. URLConnection: read a web page (from a tiny local Java web server) with headers
        HttpServer web = HttpServer.create(new InetSocketAddress("localhost", 0), 0);
        web.createContext("/", ex -> {
            byte[] body = "<h1>Hello from a Java server</h1>".getBytes();
            ex.getResponseHeaders().add("Content-Type", "text/html");
            ex.sendResponseHeaders(200, body.length);
            try (OutputStream os = ex.getResponseBody()) { os.write(body); }
        });
        web.start();
        URLConnection con = new URI("http://localhost:" + web.getAddress().getPort() + "/").toURL().openConnection();
        try (BufferedReader r = new BufferedReader(new InputStreamReader(con.getInputStream()))) {
            System.out.println("URLConnection : type=" + con.getContentType() + " length=" + con.getContentLength()
                    + " body=" + r.readLine());
        }
        web.stop(0);

        // 4. TCP: a server thread that turns text into upper case, and a client that uses it
        try (ServerSocket server = new ServerSocket(0)) {               // port 0 = any free port
            int port = server.getLocalPort();
            Thread t = new Thread(() -> {
                try (Socket s = server.accept();
                     BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
                     PrintWriter out = new PrintWriter(s.getOutputStream(), true)) {
                    out.println("ECHO: " + in.readLine().toUpperCase());
                } catch (IOException e) { e.printStackTrace(); }
            });
            t.start();
            try (Socket client = new Socket("localhost", port);
                 PrintWriter out = new PrintWriter(client.getOutputStream(), true);
                 BufferedReader in = new BufferedReader(new InputStreamReader(client.getInputStream()))) {
                out.println("hello web technology");
                System.out.println("TCP reply     : " + in.readLine());
            }
            t.join();
        }

        // 5. UDP: connectionless datagrams
        try (DatagramSocket receiver = new DatagramSocket(0); DatagramSocket sender = new DatagramSocket()) {
            byte[] msg = "UDP packet: no connection, no guarantee".getBytes();
            sender.send(new DatagramPacket(msg, msg.length, InetAddress.getLoopbackAddress(), receiver.getLocalPort()));
            DatagramPacket p = new DatagramPacket(new byte[100], 100);
            receiver.receive(p);
            System.out.println("UDP received  : " + new String(p.getData(), 0, p.getLength()) + " (" + p.getLength() + " bytes)");
        }
    }
}
