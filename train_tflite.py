import tensorflow as tf
from tflite_model_maker import image_classifier
from tflite_model_maker.image_classifier import DataLoader
import matplotlib.pyplot as plt
import tensorflow_addons as tfa
# Paths
DATASET_DIR = "balanced_dataset"
MODEL_EXPORT_DIR = "exported_model"

# Augmentation function (custom preprocessing)
def custom_augment(image, label):
    # Resize to MobileNet expected size
    image = tf.image.resize(image, (224, 224))

    # Apply augmentations
    image = tf.image.random_flip_left_right(image)
    image = tf.image.random_contrast(image, lower=0.8, upper=1.2)
    image = tf.image.random_brightness(image, max_delta=0.1)
    image = tf.image.random_hue(image, max_delta=0.05)

    # Small random rotation
    angle = tf.random.uniform([], -0.15, 0.15)  # radians ~±9°
    image = tfa.image.rotate(image, angle)

    # Mild motion blur approximation via average pooling + residual
    kernel_size = 3
    image_blur = tf.nn.avg_pool2d(tf.expand_dims(image, 0), ksize=kernel_size, strides=1, padding="SAME")
    image_blur = tf.squeeze(image_blur, 0)
    alpha = tf.random.uniform([], 0, 0.1)  # mild blur weight
    image = (1 - alpha) * image + alpha * image_blur

    return image, label

# Load dataset
train_data = DataLoader.from_folder(f"{DATASET_DIR}/train")
test_data  = DataLoader.from_folder(f"{DATASET_DIR}/test")
val_data   = DataLoader.from_folder(f"{DATASET_DIR}/val")

# Apply preprocessing pipeline
import tensorflow_addons as tfa
train_data = train_data.map(custom_augment)

# Create model
model = image_classifier.create(
    train_data,
    validation_data=val_data,
    model_spec="mobilenet_v3_small_100",  # Efficient for TFLite
    epochs=20,
    batch_size=16
)

# Evaluate
loss, acc = model.evaluate(test_data)
print(f"Test Accuracy: {acc:.4f}")

# Export TFLite
model.export(export_dir=MODEL_EXPORT_DIR)
print(f"Model exported to {MODEL_EXPORT_DIR}")
