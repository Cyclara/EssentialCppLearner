// ========================================
// 1.7 文件的读写
// 迷你记事本：写入和读取笔记
// ========================================
#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main()
{
    const string filename = "my_notes.txt";
    int choice;

    cout << "===== 迷你记事本 =====" << endl;
    cout << "1. 写入新笔记" << endl;
    cout << "2. 查看所有笔记" << endl;
    cout << "请选择（1 或 2）：";
    cin >> choice;
    cin.ignore();  // 清除输入缓冲区中的换行符

    if (choice == 1) {
        // 以追加模式打开文件
        ofstream outfile(filename, ios::app);
        if (!outfile) {
            cout << "无法打开文件！" << endl;
            return 1;
        }

        cout << "\n请输入笔记内容（输入 quit 结束）：" << endl;
        string line;
        int count = 0;
        while (getline(cin, line)) {
            if (line == "quit") break;
            outfile << line << endl;
            count++;
        }

        outfile.close();
        cout << "\n成功保存 " << count << " 条笔记到 " << filename << "！" << endl;

    } else if (choice == 2) {
        // 读取并显示文件内容
        ifstream infile(filename);
        if (!infile) {
            cout << "文件不存在，还没有写过笔记呢！" << endl;
            return 0;
        }

        cout << "\n===== 你的笔记 =====" << endl;
        string line;
        int num = 1;
        while (getline(infile, line)) {
            cout << num << ". " << line << endl;
            num++;
        }
        infile.close();

        if (num == 1) {
            cout << "（笔记是空的）" << endl;
        }

    } else {
        cout << "无效选择！" << endl;
    }

    return 0;
}
