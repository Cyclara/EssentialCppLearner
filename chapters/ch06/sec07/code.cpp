// ========================================
// 6.7 以 Template 参数作为一种设计策略
// 通过 Policy 设计组装超级赛车
// ========================================
#include <iostream>
using namespace std;

// === 这里是我们准备的一堆“零件图纸” ===

// 引擎策略件 A
class V8Engine {
public:
    void accelerate() { cout << "【引擎轰鸣】V8咆哮，瞬间提速至 120km/h！" << endl; }
};
// 引擎策略件 B
class ElectricEngine {
public:
    void accelerate() { cout << "【安静输出】电动机启动，悄无声息滑行如风~" << endl; }
};

// 悬挂策略件 A
class OffroadSuspension {
public:
    void absorb_shock() { cout << "【完美避震】越野弹簧吸收了巨大的震动，车身稳！" << endl; }
};
// 悬挂策略件 B
class CitySuspension {
public:
    void absorb_shock() { cout << "【城市地盘】压过一个小坑，咯噔了一下。" << endl; }
};

// === 这里是主体的车架 ===
// 这辆车自己没有硬编码任何底盘和引擎逻辑！全靠别人发给它的模板参数（策略）
template <typename EnginePolicy, typename SuspensionPolicy>
class Car {
private:
    EnginePolicy engine;
    SuspensionPolicy suspension;
public:
    void drive_over_bump() {
        cout << "\n--- 发车！前方发现土坑！ ---" << endl;
        engine.accelerate();
        suspension.absorb_shock();
    }
};

int main() {
    cout << "===== 怪物卡车生成 =====" << endl;
    Car<V8Engine, OffroadSuspension> monster_truck;
    monster_truck.drive_over_bump();

    cout << "\n===== 城市买菜车生成 =====" << endl;
    Car<ElectricEngine, CitySuspension> cybertruck;
    cybertruck.drive_over_bump();

    return 0;
}
