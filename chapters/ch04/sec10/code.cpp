// 4.10 重载 iostream 运算符
#include <iostream>
#include <string>
using namespace std;

class Color {
    int r, g, b;
public:
    Color() : r(0), g(0), b(0) {}
    Color(int r, int g, int b) : r(r), g(g), b(b) {}

    friend ostream& operator<<(ostream& os, const Color& c);
    friend istream& operator>>(istream& is, Color& c);
};

ostream& operator<<(ostream& os, const Color& c) {
    os << "RGB(" << c.r << ", " << c.g << ", " << c.b << ")";
    return os;
}

istream& operator>>(istream& is, Color& c) {
    cout << "R: "; is >> c.r;
    cout << "G: "; is >> c.g;
    cout << "B: "; is >> c.b;
    return is;
}

int main() {
    Color red(255, 0, 0);
    Color sky(135, 206, 235);
    cout << "红色 = " << red << endl;
    cout << "天空蓝 = " << sky << endl;

    cout << "\n自定义一个颜色：" << endl;
    Color custom;
    cin >> custom;
    cout << "你的颜色 = " << custom << endl;
    return 0;
}
