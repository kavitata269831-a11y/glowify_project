// SELECT ALL ADD BUTTONS
document.querySelectorAll(".btn-add").forEach(button => {

    button.addEventListener("click", function () {

        const product = {
            id: this.dataset.id,
            name: this.dataset.name,
            price: parseFloat(this.dataset.price),
            image: this.dataset.image,
            quantity: 1
        };

        let cart = JSON.parse(localStorage.getItem("cart")) || [];

        // check if product exists
        let existing = cart.find(item => item.id === product.id);

        if (existing) {
            existing.quantity += 1;
        } else {
            cart.push(product);
        }

        localStorage.setItem("cart", JSON.stringify(cart));

        // go to cart page
        window.location.href = "/cart/";
    });

});