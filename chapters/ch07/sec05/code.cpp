// ========================================
// 7.5 标准异常
// 最优雅的防护网：使用标准异常体系与多态捕获
// ========================================
#include <iostream>
#include <stdexcept> // 必须引入这个头文件！
#include <string>
#include <vector>
using namespace std;

// 模拟一个存在设计缺陷的功能
void trigger_logic_error() {
    cout << "  ➡️ [系统执行：尝试让宇宙除以 0]" << endl;
    throw logic_error("违反了因果律，这是一个极度严重的逻辑错误。");
}

// 模拟一个运行时的随机环境错误
void trigger_runtime_error() {
    cout << "  ➡️ [系统执行：尝试连线远端主脑]" << endl;
    throw runtime_error("网线被老鼠咬断了...");
}

// 模拟一个新手最容易犯的错误：数组越界
void trigger_out_of_range() {
    cout << "  ➡️ [系统执行：访问数据库第 100 页数据]" << endl;
    vector<int> db = {1, 2, 3}; // 我一共只有 3 页！
    
    // 如果用 std::vector 的 at() 函数，在越界时会自动扔出 out_of_range 异常！
    int secret = db.at(99); 
}

int main() {
    cout << "===== 异常攻防战 =====" << endl;
    
    try {
        cout << "[开启最高级别防御壁垒...]\n" << endl;
        
        // 我们依次解开这里的注释，看看不同的炸弹如何被同一张网截获！
        
        // 尝试炸弹 1
        trigger_logic_error();

        // 尝试炸弹 2（炸弹1爆炸后其实是走不到这里的哈！）
        // trigger_runtime_error();
        
        // 尝试炸弹 3
        // trigger_out_of_range();
        
    } 
    // 祖传无敌魔法网：抓捕任何继承自 exception 家族的成员！
    catch (const exception& ex) {
        
        cout << "\n🛡️ [全天候防护网拦截报告]:" << endl;
        // 魔法再现：what() 是一个虚函数。
        // 它会准确地告诉你刚才跑出的是 logic 还是 runtime，以及它自带的信息！
        cout << "【拦截信息】: " << ex.what() << endl;
        
    }

    cout << "\n🎉 历尽千帆，恭喜你完成了整本秘籍的修炼！" << endl;
    return 0;
}
