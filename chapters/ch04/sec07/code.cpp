// 4.7 friend 友元
#include <iostream>
using namespace std;

class SecretBox {
    friend void peek(const SecretBox& box);
private:
    string secret = "C++ 其实很好玩";
public:
    void hint() const { cout << "盒子里有个秘密……" << endl; }
};

void peek(const SecretBox& box) {
    cout << "偷看到秘密：" << box.secret << endl;
}

int main() {
    SecretBox box;
    box.hint();
    // cout << box.secret;  // 编译错误！外部不能直接访问 private
    peek(box);  // OK！peek 是 friend，拥有特权
    return 0;
}
