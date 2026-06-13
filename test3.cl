class X {
  static X X() {
    Builtin.println("Hello");
  }
}

class Main {
  static int main() {
    X x = X.new();

    return 0;
  }
}
