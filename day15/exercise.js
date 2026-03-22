// Tạo 2 biến 1 let 1 const
let oldAddress = "Ho Chi Minh";
const newAddress = "Hanoi";


// Hãy viết câu điều kiện if else
// Nếu x > 10 thì tăng x 1 đơn vị
// Nếu x < 10 thì trừ x 1 đơn vị
// Nếu x = 10 thì gán giá trị x = 0
if (x < 10) {
    x++; // x += 1;
} else if (x > 10) {
    x--;
} else if (x === 10) {
    x = 10;
}

// Hãy sửa lại đoạn code for dưới đây sao cho
// Duyệt biến a từ 5 đến 10, mỗi lần tăng 1 đơn vị
for (let a = 5; a < 11; a++) {
    text += "The number is " + a + "<br>";
}