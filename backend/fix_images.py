from app import create_app, db
from app.models.product import Product

app = create_app()
ctx = app.app_context()
ctx.push()

# Image URLs to update - using reliable direct image sources
image_updates = {
    'Espresso': 'https://www.roastmarket.de/kaffee/espresso.html',
    'Cappuccino': 'https://images.unsplash.com/photo-1607623814075-e51df1bdc82f?w=500&auto=format',
    'Latte': 'https://www.gettyimages.com/photos/latte-heart',
    'Iced Coffee': 'https://images.unsplash.com/photo-1461023058943-07fcbe16d735?w=500&auto=format',
    'Green Tea': 'https://images.unsplash.com/photo-1597318972223-e0a85be9f2a7?w=500&auto=format',
    'Croissant': 'https://en.wikipedia.org/wiki/Croissant',
    'Ham Sandwich': 'https://images.unsplash.com/photo-1553979459-d2229ba7433b?w=500&auto=format'
}

for product_name, image_url in image_updates.items():
    product = Product.query.filter_by(name=product_name).first()
    if product:
        product.image_url = image_url
        print(f'✓ Updated {product_name}: {image_url}')
    else:
        print(f'✗ Product not found: {product_name}')

db.session.commit()
print('\n✓ All image URLs updated successfully!')
