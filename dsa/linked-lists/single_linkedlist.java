class Node {

    int data;
    Node next;

    Node(int data) {
        this.data = data;
    }
}

class Singl_linkedlist {

    public static void main(String[] args) {

        Node head = new Node(10);

        head.next = new Node(20);
        head.next.next = new Node(30);

        Node temp = head;

        while(temp != null) {

            System.out.println(temp.data);

            temp = temp.next;
        }
    }
}