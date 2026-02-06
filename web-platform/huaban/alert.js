function PopupWindow(args, num, url) {
  if (num >= 1) {
    var div_box = document.querySelector('.alert');
    var body = document.querySelector('body');
    body.removeChild(div_box);
  }
  var div = document.createElement('div');
  var body = document.querySelector('body');
  mycanvas.style.backgroundColor = "#333";
  div.className = "alert";
  div.innerHTML = `
    <div class="title">` + args.title + `</div>
    <div class="main">` + args.content + `</div>
    <div class="bottom">
      <button class = "cancel">取消</button>
      <button class = "right">确定</button>
    </div>
    `;
  body.appendChild(div);
  var right = document.querySelector('.right');
  var cancel = document.querySelector('.cancel');
  var div_box = document.querySelector('.alert');
  right.onclick = function () {
    var downLoad_img = document.querySelector('.downLoad_img');
    downLoad_img.setAttribute("href", url);
    mycanvas.style.backgroundColor = "white";
    downLoad_img.click();
    div_box.style.display = "none";
  }
  cancel.onclick = function () {
    div_box.style.display = "none";
    mycanvas.style.backgroundColor = "white";
  }
};
