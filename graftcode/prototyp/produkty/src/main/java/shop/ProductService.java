package shop;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ConcurrentHashMap;

public class ProductService {
    private static final Map<Integer, Product> PRODUCTS = new ConcurrentHashMap<>();

    static {
        PRODUCTS.put(1, new Product(1, "Keyboard", 149.99, 10));
        PRODUCTS.put(2, new Product(2, "Mouse", 79.50, 5));
    }

    public static Product getProduct(int id) {
        Product product = PRODUCTS.get(id);
        if (product == null) {
            throw new IllegalArgumentException("PRODUCT_NOT_FOUND");
        }
        return product;
    }

    // dwa warianty zwracania kolekcji, żeby sprawdzić, który działa
    public static List<Product> listProducts() {
        return new ArrayList<>(PRODUCTS.values());
    }

    public static Product[] listProductsAsArray() {
        return PRODUCTS.values().toArray(new Product[0]);
    }

    // obiekt jako parametr
    public static int createProduct(Product product) {
        PRODUCTS.put(product.getId(), product);
        return product.getId();
    }

    public static void reserveStock(int id, int quantity) {
        Product product = getProduct(id);
        synchronized (product) {
            if (product.getStock() < quantity) {
                throw new IllegalStateException("OUT_OF_STOCK");
            }
            product.decreaseStock(quantity);
        }
    }
}
