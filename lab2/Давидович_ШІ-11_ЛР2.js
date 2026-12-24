class DefSet {
    constructor(...elements) {
        this.set = new Set(elements);
        if (this.validation()){
            this.vector = this.create_vector();
            this.cardinality = this.set.size;
            this.power_set = this.create_power_set(this.set);
        }
    }

    validation() {
        for (let el of this.set) {
            if (!Number.isInteger(el)){
                this.set = null;
                console.log("Введена множина значень виходить за межі універсуму(цілі числа)");
                return 0;
            }
        }
        return 1;
    }

    create_vector() {
        let max = Math.max(...this.set);
        let vector = new Array(max*2+1).fill(0);
        for (let el of this.set) {
            vector[this.hash(el)] = 1;
        }
        return vector;
    }

    create_power_set(current_set) {
        if (current_set.size == 0) return new Set([new Set()]);
        let newSet = new Set();
        let deleted = current_set.values().next().value;
        let subset = current_set.difference(new Set([deleted]));

        let power_set = this.create_power_set(subset);

        for (let sub of power_set){
            newSet.add(new Set([...sub, deleted]));
            newSet.add(sub);
        }

        return newSet;
    }

    hash(n) {
        if (n>=0) return n*2;
        if (n<0) return -n*2-1;
    }
}

class Algebra {
    constructor(Set1, Set2){
        this.Set1 = Set1;
        this.Set2 = Set2;
        this.vector1 = Set1.vector;
        this.vector2 = Set2.vector;
        this.max = Math.max(this.vector1.length, this.vector2.length);
        this.vector1 = Array.from({length: this.max}, (_, i) => this.vector1[i]==1 ? this.vector1[i] : 0);
        this.vector2 = Array.from({length: this.max}, (_, i) => this.vector2[i]==1 ? this.vector2[i] : 0);
    }
    cap() {
        let newVector = new Array(this.max).fill(0);
        for (let i = 0; i<this.max; i++){
            if (this.vector1[i]==1 && this.vector2[i]==1) newVector[i]=1;
        }
        return newVector;
    }

    cup() {
        let newVector = new Array(this.max).fill(0);
        for (let i = 0; i<this.max; i++){
            if (this.vector1[i]==1 || this.vector2[i]==1) newVector[i]=1;
        }
        return newVector;
    }

    diff() {
        let newVector = new Array(this.max).fill(0);
        for (let i = 0; i<this.max; i++){
            if (this.vector1[i]==1 && this.vector2[i]==0) newVector[i]=1;
        }
        return newVector;
    }

    sym_diff() {
        let newVector = new Array(this.max).fill(0);
        for (let i = 0; i<this.max; i++){
            if (this.vector1[i]==1 && this.vector2[i]==0 || this.vector1[i]==0 && this.vector2[i]==1) newVector[i]=1;
        }
        return newVector;
    }
}

function Dhash(n) {
    if (n%2==0) return n/2;
    if (n%2==1) return -((n+1)/2);
}

function neg(vector) {
    return Array.from({length: vector.length}, (_,i) => vector[i]==1 ? 0 : 1);
}

function vector_to_set(vector) {
    const max = vector.length;
    let newSet = new Set();

    for (let i = 0; i<max; i++){
        if (vector[i]==1) newSet.add(Dhash(i))
    }

    return newSet;
}

function calculate(A,B){
    const space = new Algebra(A,B);
    console.log("множина н.1: ");
    console.log(A.set);
    console.log("множина н.2: ");
    console.log(B.set);

    const ABcap = vector_to_set(space.cap());
    const ABsym_diff = vector_to_set(space.sym_diff());

    const ABcapSet = new DefSet(...ABcap);
    const ABsym_diffSet = new DefSet(...ABsym_diff);

    console.log("переріз множин: ");
    console.log(ABcapSet.set);
    console.log("його потужність: ");
    console.log(ABcapSet.cardinality);
    console.log("симетрична різниця множин: ");
    console.log(ABsym_diffSet.set);
    console.log("її потужність: ");
    console.log(ABsym_diffSet.cardinality);
}