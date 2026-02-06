// 获取弹窗元素
var modal = document.getElementById("myModal");

// 获取 <span> 元素，用于关闭弹窗
var span = document.getElementsByClassName("close")[0];
const button = document.querySelector('#bttn')
button.onclick = function () {
  modal.style.display = "none";
}

// 当用户点击 <span> (x), 关闭弹窗
span.onclick = function () {
  modal.style.display = "none";
}

// 当用户点击任何地方时，关闭弹窗，下面这段代码是可选的
window.onclick = function (event) {
  if (event.target == modal) {
    modal.style.display = "none";
  }
}

// 页面加载完毕后显示弹窗
window.onload = function () {
  modal.style.display = "block";
}
