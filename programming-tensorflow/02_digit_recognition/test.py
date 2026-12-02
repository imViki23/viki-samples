import numpy as np
from PIL import Image
from tensorflow import keras

# 1. Load saved .keras model
model = keras.models.load_model("digit_model.keras")

# 2. Evaluate on MNIST test set
(_, _), (x_test, y_test) = keras.datasets.mnist.load_data()
x_test_norm = (x_test.astype("float32") / 255.0)[..., np.newaxis]

loss, acc = model.evaluate(x_test_norm, y_test, verbose=0)
print(f"Loaded model test accuracy: {acc:.4f}")

# 3. Predict on first 10 test images
probs = model.predict(x_test_norm[:10], verbose=0)
for idx in range(10):
    pred = int(np.argmax(probs[idx]))
    conf = float(np.max(probs[idx]))
    print(f"Sample {idx}: predicted={pred} ({conf:.2%}), actual={int(y_test[idx])}")


# 4. Optional: predict from a custom image file
def predict_digit_image(image_path: str, invert_colors: bool = False) -> tuple[int, float]:
    img = Image.open(image_path).convert("L").resize((28, 28))
    arr = np.asarray(img, dtype="float32")
    if invert_colors:
        arr = 255.0 - arr
    arr = (arr / 255.0)[np.newaxis, ..., np.newaxis]
    pred_probs = model.predict(arr, verbose=0)[0]
    return int(np.argmax(pred_probs)), float(np.max(pred_probs))


# Example:
# digit, confidence = predict_digit_image("digit.png", invert_colors=True)
# print(f"Custom image -> digit: {digit}, confidence: {confidence:.2%}")