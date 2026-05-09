import java.sql.Connection;
import java.sql.DriverManager;

class JDBCConnection {

    public static void main(String[] args) {

        try {

            Connection con = DriverManager.getConnection(
                "jdbc:mysql://localhost:3306/test",
                "root",
                "password"
            );

            System.out.println("Connection Successful");

        } catch(Exception e) {

            System.out.println(e);
        }
    }
}