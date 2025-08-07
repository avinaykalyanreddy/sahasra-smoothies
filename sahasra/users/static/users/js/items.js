let cart = {};

function addToCart(id, name, price) {
  if (cart[id]) {
    cart[id].quantity += 1;
  } else {
    cart[id] = {
      'id': id,
      'name': name,
      'price': price,
      'quantity': 1
    };
  }

  console.log(cart);
  alert(`${name} added to cart!`);
}
