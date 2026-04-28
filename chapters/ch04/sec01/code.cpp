// ========================================
// 4.1 实现一个 Class
// 学生信息管理——体验封装
// ========================================
#include <iostream>
#include <string>
using namespace std;

class Student {
private:
    string name;
    int age;
    double score;

public:
    // 设置信息（带数据验证）
    void set_info(string n, int a, double s) {
        name = n;
        age = (a > 0 && a < 150) ? a : 0;
        score = (s >= 0 && s <= 100) ? s : 0;
    }

    // 获取信息
    string get_name() { return name; }
    double get_score() { return score; }

    // 自我介绍
    void introduce() {
        cout << "我叫" << name << "，今年" << age
             << "岁，成绩" << score << "分。";
        if (score >= 90) cout << " 🌟优秀！";
        else if (score >= 60) cout << " ✅及格";
        else cout << " ❌需要努力";
        cout << endl;
    }
};

int main() {
    Student s;

    cout << "请输入学生姓名：";
    string name; cin >> name;
    cout << "请输入年龄：";
    int age; cin >> age;
    cout << "请输入成绩（0~100）：";
    double score; cin >> score;

    s.set_info(name, age, score);
    cout << "\n学生信息：" << endl;
    s.introduce();

    return 0;
}
