/* Extra service controls are instantiated only when More services opens. */
window.RCMLocatorMore = function(root, types, createChoice) {
  var fragment = document.createDocumentFragment();
  types.forEach(function(type) { fragment.appendChild(createChoice(type)); });
  root.replaceChildren(fragment);
};
