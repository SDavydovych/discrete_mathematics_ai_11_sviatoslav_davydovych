//x ⇒ ((x ∨ y) ∨ z)

// список усіх інтерпретацій
let comb = [[0,0,0],[0,0,1],[0,1,0],[0,1,1],[1,0,0],[1,0,1],[1,1,0],[1,1,1]];

function implication(a,b) {
    return +(!a || b);
};

function disjunction(a,b) {
    return +(a || b);
};

function validation(n, varSym) {
    if (n != 0 && n != 1) {
        console.log('некоректне значення для змінної' + varSym);
        return 0;
    }
    return 1;
};

// повертає "рядок таблиці"
function calculate([x, y, z]) {
    // покроковий обрахунок операцій
    let op1 = disjunction(x,y);
    let op2 = disjunction(op1,z);
    let op3 = implication(x, op2);

    return [x, y, z, op1, op2, op3];
};

// рахує конкретну інтерпретацію на основі масиву логічних значень
function calculateSpecific(arr) {
    // перевірка правильності отриманих даних
    if (!(validation(arr[0], 'x') && validation(arr[1], 'y') && validation(arr[2], 'z'))) return;

    // отримання та вивід даних у консоль
    let [x, y, z, op1, op2, op3] = calculate(arr);

    console.log('змінні:');
    console.log('x = '+x);
    console.log('y = '+y);
    console.log('z = '+z);

    console.log('результати дій:');
    console.log('Дія 1(x ∨ y): '+op1);
    console.log('Дія 2((x ∨ y) ∨ z): '+op2);
    console.log('Дія 3(x ⇒ ((x ∨ y) ∨ z): '+op3);
};

function createTable() {
    console.log(`Словник операцій:\n
    1: x ∨ y
    2: (x ∨ y) ∨ z
    3: x ⇒ ((x ∨ y) ∨ z)
    `);
    console.log('x | y | z | 1 | 2 | 3');

    // циклічний вивід рядків таблиці
    for (let i of comb) {
        console.log(calculate(i).join(' | '));
    }
};