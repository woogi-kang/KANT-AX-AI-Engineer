# 79 · JS 14: 클래스로 객체 찍어 내기

> 70에서는 메뉴 하나를 객체 `{ name: "라떼", price: 5000 }`로 손으로 적었어요. 메뉴가 늘면 키를 매번 다시 적고, 오타가 나도 오류 없이 `undefined`가 돼요. 이번에는 `class`로 틀을 한 번 만들고 `new`로 같은 모양 객체를 찍어 내요. 파이썬 24~26의 붕어빵 틀(클래스)과 붕어빵(객체)을 옆에 두고 같은 점과 다른 점을 짚어요. 실습은 66에서 만든 `~/js-basics` 폴더의 `main.js`를 이어서 고쳐요.

<!-- curriculum:top -->

| 슬&#8288;라&#8288;이&#8288;드 | 이전 챕터 | 다음 챕터 |
| --- | --- | --- |
| [브라우저로 열기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/79-js-classes/js-classes-slides.html) · [PDF 받기](https://woogi-kang.github.io/fullstack-ax-ai-engineer/79-js-classes/js-classes-slides.pdf) | [78 · JS 13: 동기와 비동기, 기다리는 일을 순서대로](../78-js-async) | 준비 중 |

<!-- /curriculum:top -->

## 학습 목표

- `class`와 `constructor`로 틀을 만들고 `new`로 객체를 찍을 수 있어요.
- `this`가 지금 찍고 있는 그 객체라는 것을 알고 `this.name = name`을 읽을 수 있어요.
- 메서드를 만들어 부르고, `return`으로 값을 돌려받고, `if`로 막으며 객체 안의 값을 바꿀 수 있어요.
- 기본값, 재료로 받지 않는 처음 값, `toString`을 쓸 수 있어요.
- 찍은 객체를 배열에 담아 70의 `for...of`, `map`, `filter`로 다룰 수 있어요.
- `extends`와 `super()`로 틀을 물려받고, 같은 이름 메서드로 덮어쓰고, `instanceof`로 어느 틀인지 물을 수 있어요.
- 파이썬 클래스(24~26)와 JS 클래스를 줄마다 맞춰 읽을 수 있어요.
- 클래스에서 자주 나는 오류 여섯 가지를 읽고 고칠 수 있어요.

## 시작하기 전에

- 66의 `~/js-basics` 폴더와 Node.js를 그대로 써요. VS Code에서 폴더를 열고 Terminal 메뉴의 New Terminal로 아래쪽 터미널을 연 뒤, `main.js`를 고쳐 저장하고 `node main.js`를 쳐요.
- 저장하면 Prettier가 줄을 정리해요. 저장하지 않고 실행하면 예전 내용이 실행되니 탭의 흰 점을 확인해요.
- 66의 템플릿 문자열, 67의 비교와 삼항 연산자, `if`, 68의 `for`, 69의 함수와 기본값, 70의 객체와 배열, `for...of`, `map`, `filter`를 이어서 써요. 71~78에서 배운 배열 메서드, JSON, DOM, 이벤트, 예외 처리, 펼치기, 비동기는 이 챕터에서 다시 다루지 않아요.
- 파이썬 비교는 24(클래스, `__init__`, `self`, 메서드), 25(`__str__`, `__repr__`, 객체 리스트), 26(상속, `super()`, `isinstance`), 28(장바구니)을 다시 봐요.

## 구성

| 파트 | 쪽 | 내용 |
| --- | --- | --- |
| 들어가기 | 1~3 | 표지, 순서, `js-basics` 폴더와 `node main.js` |
| 1 · 틀 만들고 객체 찍기 | 4~8 | 객체를 손으로 적을 때의 불편, 틀과 객체 큰 그림, `class`와 `constructor`와 `new`, `new`를 칠 때 일어나는 세 단계, `this` |
| 2 · 메서드 | 9~14 | 메서드 만들고 부르기, `return`, 값 바꾸기와 `if`로 막기, 기본값과 처음 값, `toString`, 객체를 배열에 담기 |
| 3 · 상속 | 15~18 | 같은 줄이 두 번 나오는 틀, `extends`와 `super()`, 덮어쓰기와 `super.메서드()`, `instanceof` |
| 4 · 파이썬 클래스와 비교 | 19~21 | 24의 붕어빵 틀, 26의 `Animal`과 `Dog`, 비교표 |
| 5 · 오류와 함정 | 22~27 | `new` 빠짐, `this.` 빠짐, 메서드 사이 쉼표, 메서드 앞 `function`, `super()` 빠짐, 틀을 적기 전에 `new` |
| 6 · 실제 상황 | 28~30 | 장바구니 `Cart`, 스탬프 카드, 음료와 디저트 메뉴판 |
| 정리 | 31~33 | 막힐 때, 언제 무엇을 쓰는지, 한 장 요약 |

## 핵심 개념

```
class Menu                     틀: 어떤 칸이 있는지 정해요
  constructor(name, price)     new를 칠 때 저절로 불려요
    this.name = name           this는 지금 찍고 있는 그 객체

new Menu("라떼", 5000)    →    Menu { name: '라떼', price: 5000 }
new Menu("모카", 5500)    →    Menu { name: '모카', price: 5500 }
```

- `new Menu(...)`는 빈 객체를 만들고, 그 객체를 `this`로 두고 `constructor`를 부른 뒤, 다 채운 객체를 돌려줘요.
- 메서드는 `intro() { }`처럼 이름과 괄호만 적어요. `function`과 쉼표를 붙이지 않아요.
- `a.intro()`처럼 점 앞에 있는 객체가 그 메서드의 `this`예요. 메서드 안에서 객체의 칸은 늘 `this.price`처럼 꺼내요.
- `class Drink extends Menu`는 `Menu`의 칸과 메서드를 물려받아요. 자식 `constructor`에서는 `this`를 쓰기 전에 `super(name, price)`를 먼저 불러요.
- 자식 틀에 같은 이름 메서드를 만들면 자식 것이 불려요. 부모 것도 쓰려면 `super.intro()`를 불러요.

| 하는 일 | JS | 파이썬 (24~26) |
| --- | --- | --- |
| 틀 만들기 | `class Menu {` | `class Menu:` |
| 찍을 때 불리는 함수 | `constructor(name, price) {` | `def __init__(self, name, price):` |
| 지금 그 객체 | `this.name` | `self.name` |
| 객체 찍기 | `new Menu("라떼", 5000)` | `Menu("라떼", 5000)` |
| 메서드 만들기 | `intro() {` | `def intro(self):` |
| 글자로 바꾸기 | `toString() {` | `def __str__(self):` |
| 물려받기 | `class Drink extends Menu {` | `class Drink(Menu):` |
| 부모 constructor | `super(name, price);` | `super().__init__(name, price)` |
| 부모 메서드 | `super.intro();` | `super().intro()` |
| 어느 틀인지 | `latte instanceof Menu` | `isinstance(latte, Menu)` |

## 실습

`main.js` 내용을 아래 코드로 바꾸고 저장한 뒤, 터미널에서 실행해요. 출력은 Node.js v22.23.5로 실제로 실행한 결과예요.

```bash
cd ~/js-basics
node main.js
```

### 1. 틀 만들고 찍기

```js
class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }
}

const latte = new Menu("라떼", 5000);
console.log(latte);
console.log(latte.name);
```

```
Menu { name: '라떼', price: 5000 }
라떼
```

`{ }` 앞에 틀 이름 `Menu`가 붙어요. 괄호 안은 70의 객체와 같아요.

### 2. 메서드와 return

```js
class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }

  intro() {
    console.log(`${this.name}는 ${this.price}원이에요`);
  }

  total(qty) {
    return this.price * qty;
  }
}

const a = new Menu("아메리카노", 4500);
const b = new Menu("라떼", 5000);
a.intro();
b.intro();
console.log(b.total(3));
```

```
아메리카노는 4500원이에요
라떼는 5000원이에요
15000
```

### 3. 메서드로 값 바꾸고 if로 막기

```js
class Menu {
  constructor(name, price, stock) {
    this.name = name;
    this.price = price;
    this.stock = stock;
  }

  sell(qty) {
    if (qty > this.stock) {
      console.log(`${this.name} 재고가 모자라요 (남은 ${this.stock}잔)`);
      return;
    }
    this.stock -= qty;
    console.log(`${this.name} ${qty}잔 팔았어요, 남은 ${this.stock}잔`);
  }
}

const latte = new Menu("라떼", 5000, 5);
latte.sell(2);
latte.sell(4);
console.log(latte.stock);
```

```
라떼 2잔 팔았어요, 남은 3잔
라떼 재고가 모자라요 (남은 3잔)
3
```

### 4. 기본값, 처음 값, toString

```js
class Menu {
  constructor(name, price, size = "M") {
    this.name = name;
    this.price = price;
    this.size = size;
    this.sold = 0;
  }

  toString() {
    return `${this.name} ${this.price}원`;
  }
}

const a = new Menu("라떼", 5000);
const b = new Menu("라떼", 5500, "L");
console.log(a);
console.log(b);
console.log(`오늘의 추천: ${a}`);
```

```
Menu { name: '라떼', price: 5000, size: 'M', sold: 0 }
Menu { name: '라떼', price: 5500, size: 'L', sold: 0 }
오늘의 추천: 라떼 5000원
```

`toString`이 없으면 글자 속에서 `[object Object]`가 나와요.

### 5. 물려받기와 덮어쓰기

```js
class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }

  intro() {
    console.log(`${this.name}는 ${this.price}원이에요`);
  }
}

class Drink extends Menu {
  constructor(name, price, hot) {
    super(name, price);
    this.hot = hot;
  }

  intro() {
    super.intro();
    console.log(this.hot ? "  따뜻하게 나가요" : "  차갑게 나가요");
  }
}

const cake = new Menu("치즈케이크", 6000);
const latte = new Drink("라떼", 5000, true);
cake.intro();
latte.intro();
console.log(latte instanceof Menu);
console.log(cake instanceof Drink);
```

```
치즈케이크는 6000원이에요
라떼는 5000원이에요
  따뜻하게 나가요
true
false
```

### 6. 장바구니 Cart

```js
class Menu {
  constructor(name, price) {
    this.name = name;
    this.price = price;
  }
}

class Cart {
  constructor() {
    this.items = [];
  }

  add(menu, qty) {
    this.items.push({ menu: menu, qty: qty });
  }

  total() {
    let sum = 0;
    for (const it of this.items) {
      sum += it.menu.price * it.qty;
    }
    return sum;
  }
}

const cart = new Cart();
cart.add(new Menu("아메리카노", 4500), 2);
cart.add(new Menu("라떼", 5000), 1);
console.log(cart.items.length);
console.log(cart.total());
```

```
2
14000
```

## 명령어 요약

| 명령 | 하는 일 |
| --- | --- |
| `class Menu { }` | 틀 만들기, 이름은 대문자로 시작 |
| `constructor(name, price) { }` | `new`를 칠 때 불리는 함수 |
| `this.name = name;` | 이 객체의 `name` 칸에 받은 값 넣기 |
| `this.sold = 0;` | 재료로 받지 않는 처음 값 |
| `constructor(name, size = "M") { }` | 안 넣으면 쓰는 기본값 |
| `const latte = new Menu("라떼", 5000);` | 틀로 객체 찍기 |
| `intro() { }` | 메서드 만들기 |
| `latte.intro()` | 메서드 부르기, 점 앞의 객체가 `this` |
| `total(qty) { return this.price * qty; }` | 값을 돌려주는 메서드 |
| `toString() { return "..."; }` | 글자 속에 넣을 때 보일 글자 |
| `class Drink extends Menu { }` | 틀 물려받기 |
| `super(name, price);` | 부모 `constructor` 부르기, 자식 `constructor` 첫 줄 |
| `super.intro();` | 부모 메서드 부르기 |
| `latte instanceof Menu` | 그 틀(과 부모 틀)로 찍었으면 `true` |

## 문제 해결

| 메시지 | 원인 | 해결 |
| --- | --- | --- |
| `TypeError: Class constructor Menu cannot be invoked without 'new'` | `new`를 빼고 틀을 불렀어요 | `new Menu("라떼", 5000)` |
| `ReferenceError: price is not defined` | 메서드 안에서 `this.`를 뺐어요 | `this.price` |
| `SyntaxError: Unexpected token ','` | 메서드 사이에 쉼표를 찍었어요 | 쉼표를 지우고 줄만 바꿔요 |
| `SyntaxError: Unexpected identifier 'intro'` | 메서드 앞에 `function`을 붙였어요 | `intro() { }` |
| `ReferenceError: Must call super constructor in derived class before accessing 'this' or returning from derived constructor` | 자식 `constructor`에서 `super()`를 안 불렀어요 | 첫 줄에 `super(name, price);` |
| `ReferenceError: Cannot access 'Menu' before initialization` | 틀을 적기 전에 `new`를 쳤어요 | `class`를 파일 위쪽으로 옮겨요 |
| `[object Object]` | 글자 속에 객체를 넣었어요 | `toString()`을 만들어요 |
| `[Function: total]` | 메서드를 괄호 없이 꺼냈어요 | `latte.total(2)`처럼 괄호까지 |
| `undefined` | `constructor`에서 `this`에 안 넣은 칸이거나 칸 이름 오타예요 | `this.칸 = 값;` 줄을 확인해요 |
| `TypeError: back.intro is not a function` | 72의 `JSON.parse`로 되돌린 값은 칸만 남은 그냥 객체예요 | 메서드가 필요하면 `new Menu(back.name, back.price)`로 다시 찍어요 |

## 강사용

<details>
<summary>파일 구조와 다시 만드는 법</summary>

```
slides/
  deck.json        슬라이드 순서와 파트 구분
  *.html           한 장에 한 파일 (1920×1080, 발표자 노트는 <aside>)
tools/
  snippets/        장마다 넣은 main.js 원본 (저장 전 모양)
  py/              파이썬 비교 칸 원본 (24 Bread, 26 Animal과 Dog)
  run_node.js      snippets를 Prettier로 정리해 ~/js-basics에서 node main.js로 실행하고, py/를 python3로 실행해요
  capture.cjs      run_node.js가 불러요. console 호출마다 출력이 어디서 끝나는지 나눠 적어요
  out/             Prettier가 정리한 코드와 node.json(터미널 출력, 파이썬 출력)
  gen.py           이 챕터의 장 생성
js-classes-slides.html   배포용 HTML
js-classes-slides.pdf    슬라이드 PDF
```

- 터미널 줄은 Node.js v22.23.5에서 `FORCE_COLOR=1`로 실제로 실행한 출력(색 포함)이고, 터미널 창은 그 출력으로 그린 그림이에요. 경로 `/Users/haneul/js-basics`는 수강생 화면과 비슷하게 보이려고 만든 폴더예요.
- 오류 장의 `at` 줄은 Node 안쪽 줄 하나까지만 남기고 줄였어요. 메서드 사이 쉼표와 `function` 장은 Prettier가 문법 오류로 정리하지 못해 저장 전 모양 그대로예요.
- 파이썬 칸은 Python 3로 실제로 실행한 출력이에요. `<__main__.Bread object at 0x...>`의 주소는 실행할 때마다 달라요.
- 66~70의 약속을 따라요. 큰따옴표와 세미콜론(Prettier), `let`과 `const`만, `alert` `prompt`는 쓰지 않아요.

명령은 이 폴더에서 쳐요.

```bash
node tools/run_node.js
python3 tools/gen.py slides
node ../tools/check.js slides shots
node ../tools/boxcheck.js slides
node ../tools/build_player.js slides js-classes-slides.html
node ../tools/export.js slides js-classes-slides.pdf
```

</details>

---

<!-- curriculum:nav -->

[← 이전: 78 · JS 13: 동기와 비동기, 기다리는 일을 순서대로](../78-js-async) · [커리큘럼](../README.md)

<!-- /curriculum:nav -->
