// ========================================
// 1.5 Array 与 Vector
// 动态输入成绩并计算统计数据
// ========================================
#include <iostream>
#include <vector>
using namespace std;

int main()
{
    vector<int> grades;

    cout << "===== 成绩统计工具 =====" << endl;
    cout << "请逐个输入成绩（输入 -1 结束输入）：\n" << endl;

    int input;
    while (true) {
        cout << "成绩：";
        cin >> input;

        if (input == -1) {
            break;  // 用户输入 -1 表示结束
        }
        grades.push_back(input);
    }

    // 检查是否有数据
    if (grades.size() == 0) {
        cout << "你没有输入任何成绩！" << endl;
        return 0;
    }

    // 计算总分、最高分、最低分
    int total = 0;
    int highest = grades[0];
    int lowest = grades[0];

    for (int i = 0; i < grades.size(); i++) {
        total += grades[i];
        if (grades[i] > highest) {
            highest = grades[i];
        }
        if (grades[i] < lowest) {
            lowest = grades[i];
        }
    }

    double average = (double)total / grades.size();

    cout << "\n===== 统计结果 =====" << endl;
    cout << "共输入 " << grades.size() << " 个成绩" << endl;
    cout << "总分：" << total << endl;
    cout << "平均分：" << average << endl;
    cout << "最高分：" << highest << endl;
    cout << "最低分：" << lowest << endl;

    return 0;
}
