function loadCart(){

    let cart = JSON.parse(localStorage.getItem("cart")) || [];
    let tbody = document.getElementById("cart-body");

    tbody.innerHTML = "";

    let grandTotal = 0;

    cart.forEach((item,index)=>{

        let total = item.price * item.quantity;
        grandTotal += total;

        tbody.innerHTML += `
        <tr>
            <td>${item.name}</td>

            <td><img src="${item.image}"></td>

            <td>₹${item.price}</td>

            <td>
                <button class="qty-btn" onclick="decreaseQty(${index})">-</button>
                ${item.quantity}
                <button class="qty-btn" onclick="increaseQty(${index})">+</button>
            </td>

            <td>₹${total}</td>

            <td>
                <button onclick="removeItem(${index})">X</button>
            </td>
        </tr>
        `;
    });

    document.getElementById("grand-total").innerText = grandTotal;
}


function increaseQty(index){
    let cart = JSON.parse(localStorage.getItem("cart"));
    cart[index].quantity++;
    localStorage.setItem("cart", JSON.stringify(cart));
    loadCart();
}

function decreaseQty(index){
    let cart = JSON.parse(localStorage.getItem("cart"));

    if(cart[index].quantity > 1){
        cart[index].quantity--;
    }

    localStorage.setItem("cart", JSON.stringify(cart));
    loadCart();
}

function removeItem(index){
    let cart = JSON.parse(localStorage.getItem("cart"));
    cart.splice(index,1);
    localStorage.setItem("cart", JSON.stringify(cart));
    loadCart();
}

function placeOrder(){

    let cart = JSON.parse(localStorage.getItem("cart")) || [];

    if(cart.length === 0){
        alert("Cart is empty!");
        return;
    }

    window.location.href = "/checkout/";
}

loadCart();
