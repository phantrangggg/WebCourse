// 1. Yêu cầu: Hãy học hỏi đoạn code ví dụ dưới đây và viết 1 function mới.
// Mục tiêu của function này là để tính tuổi hiện tại, với input truyền vào là năm sinh của người đó.
function calculateAge(birthYear) {
    const currentYear = 2026;
    return currentYear - birthYear;
}
let age = calculateAge(2011);
console.log(age);

// 2. Yêu cầu: Hãy viết 1 function nhận vào tên của người dùng, sau đó hiển thị "Xin chào" + tên người đó!
function hello(name){
    console.log("Hello " + name);
}
Xinchao("A")

// 3. Hãy học hỏi ví dụ code dưới đây và tạo mới 1 mảng chứa danh sách các thành viên trong gia đình
// Sau đó hãy in ra độ dài của array, in ra phần tử ở vị trí cuối của array
const family = ["Dad", "Mom", "Brother", "Sister"];
let length = family.length;
let member = family[family.length-1];

// 4. Hãy học hỏi ví dụ dưới đây và code 1 vòng while, với logic là: khi mà i > 0 thì trừ i 1 đơn vị
while (i > 0) {
    text += "The number is " + i;
    i--;
}