#include <iostream>
#include <iomanip>
#include <vector>

using namespace std;

string textAnswer(bool I){
    return I ? "ТАК\n" : "НІ\n";
}

// введення значень з циклічною валідацією
int getValidInt(const string& prompt, int min=1, int max=10000){
    int value;
    do{
        cout << prompt;
        cin >> value;

        if (cin.fail()){
            cout << "Помилка вводу!\n";

            // при помилці очищує потік для наступного введення
            cin.clear();
            cin.ignore(10000, '\n');
            continue;
        }

        if (value<min || value>max){
            cout << "Помилка вводу!\n";
        }
    } while(value<min || value>max);

    // очищення потоку після введення
    cin.ignore(10000, '\n');
    return value;
}

void writeValidElements(const string& prompt, vector<int>& set, int min=1, int max=10000){
    do{
        cout << prompt;
        
        bool success = true;
        for(int &num : set){
            cin >> num;

            if (cin.fail() || num < min || num > max){
                success = false;
                break;
            }
        }

        if (!success){
            cout << "Помилка вводу!\n";

            cin.clear();
            cin.ignore(10000, '\n');
            continue;
        }
        break;
    } while(true);
    cin.ignore(10000, '\n');
}

// вивід матриці відношень
void printRelationMatrix(const vector<int>& set1, const vector<int>& set2, int width){
    cout << "Матриця бінарних відношень\n"; 
    
    // формує заголовок set2
    cout << setw(width) << "";
    for (int num : set2){
        cout << setw(width) << num;
    }
    cout << "\n";

    // set1 + значення результуючої матриці
    for (int i = 0; i<set1.size(); i++){
        cout << setw(width) << set1[i];
        for (int j = 0; j<set2.size(); j++){
            int value = (2*set1[i]+1)<set2[j] ? 1 : 0;
            cout << setw(width) << value;
        }
        cout << "\n";
    }
}
//функціональне, ін'єкція, сюр'єкція, бієкція
void printMatrixProperty(const vector<int>& set1, const vector<int>& set2){
    bool bijection=true, surjection=true, injection=true, functional=true;

    vector<int> numX_Y(set1.size()); // лічильник відображень x->y
    vector<int> numY_X(set2.size()); // лічильник відображень y->x

    for (int i = 0; i<set1.size(); i++){
        for (int j = 0; j<set2.size(); j++){
            int value = (2*set1[i]+1)<set2[j] ? 1 : 0;
            numX_Y[i]+=value;
            numY_X[j]+=value;
        }
    }

    // якщо x не дає єдиного y, відношення не функціональне
    for (int i = 0; i<set1.size(); i++){
        if (numX_Y[i]!=1){
            functional=false;
            break;
        }
    }

    // якщо y має більш ніж одне відображення, відношення не ін'єкція
    for (int i = 0; i<set2.size(); i++){
        if (numY_X[i]>1){
            injection=false;
            break;
        }
    }
    
    // якщо для якогось y немає x, відношення не сюр'єкція
    for (int i = 0; i<set2.size(); i++){
        if (numY_X[i]==0){
            surjection=false;
            break;
        }
    }
    // сюр'єктивне та бієктивне відношення має бути функціональним
    if (!functional){
        injection=false;
        surjection=false;
    }

    // один з трьох типів не виконується - не бієкція
    if (!functional || !injection || !surjection){
        bijection = false;
    }
    
    cout << "Відношення є ін'єктивним: "  << textAnswer(injection);
    cout << "Відношення є сюр'єктивним: "  << textAnswer(surjection);
    cout << "Відношення є функціональним: "  << textAnswer(functional);
    cout << "Відношення є бієктивним: "  << textAnswer(bijection);

}

int main(){
    int set1_size = getValidInt("Введіть потужність першої множини: ");
    int set2_size = getValidInt("Введіть потужність другої множини: ");

    vector<int> set1(set1_size);
    vector<int> set2(set2_size);
    writeValidElements("Введіть елементи першої множини: ", set1);    
    writeValidElements("Введіть елементи другої множини: ", set2);

    int width = getValidInt("Введіть ширину комірки таблиці: ", 3, 20);

    cout << left; // елементи в комірках виводяться зліва
    printRelationMatrix(set1, set2, width);
    printMatrixProperty(set1, set2);
    cout << "\n";
    return 0;
}