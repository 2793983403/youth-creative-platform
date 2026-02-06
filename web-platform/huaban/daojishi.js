document.querySelector('.kaishi').addEventListener('click', function () {
  document.querySelector('.kaishi').style.display = 'none'
  document.querySelector('.container').style.display = 'block'
})


document.querySelector('.begin').addEventListener('click', function () {
  document.querySelector('.container').style.display = 'none'
})
function startCountdown() {
  var hours = document.getElementById('hours').value;
  var minutes = document.getElementById('minutes').value;
  var seconds = document.getElementById('seconds').value;

  var totalSeconds = parseInt(hours) * 3600 + parseInt(minutes) * 60 + parseInt(seconds);

  var countdown = setInterval(function () {
    if (totalSeconds <= 5) {
      document.getElementById('countdown').style.color = 'rgba(234, 35, 48, 0.897)'
    }
    if (totalSeconds <= 0) {
      clearInterval(countdown);
      document.getElementById('countdown').innerHTML = '倒计时结束';
      return;
    }

    totalSeconds--;

    var hoursLeft = Math.floor(totalSeconds / 3600);
    var minutesLeft = Math.floor((totalSeconds - (hoursLeft * 3600)) / 60);
    var secondsLeft = totalSeconds - (hoursLeft * 3600) - (minutesLeft * 60);

    hoursLeft = hoursLeft < 10 ? '0' + hoursLeft : hoursLeft;
    minutesLeft = minutesLeft < 10 ? '0' + minutesLeft : minutesLeft;
    secondsLeft = secondsLeft < 10 ? '0' + secondsLeft : secondsLeft;

    document.getElementById('countdown').innerHTML = hoursLeft + ' : ' + minutesLeft + ' : ' + secondsLeft;
  }, 1000);
}
