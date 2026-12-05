// The Router's Alibi — tiny page behaviour. No network, no tracking.

(function () {
  var alibi = document.getElementById("alibi");
  var count = document.getElementById("char-count");
  var button = document.getElementById("reveal");
  var spoken = document.getElementById("spoken");

  // The line on the page is the entry itself; count its characters
  // (the gate allows 1 to 140) instead of hard-coding the number.
  if (alibi && count) {
    count.textContent = alibi.textContent
      .replace(/\s+/g, " ")
      .trim().length;
  }

  if (button && spoken) {
    button.addEventListener("click", function () {
      spoken.hidden = false;
      button.disabled = true;
      button.textContent = "Statement recorded.";
      if (alibi) {
        alibi.scrollIntoView({ block: "nearest" });
      }
    });
  }
})();
