#-------------------------------------------------------------------------------
# B.TECH 3RD YEAR ML PROJECT: PLANT DISEASE CLASSIFICATION USING CNN
# Technology: Python (Anaconda), TensorFlow/Keras
# Dataset Structure: Separate Train, Validation, and Test folders
#-------------------------------------------------------------------------------

import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
import numpy as np
import matplotlib.pyplot as plt
import os
import warnings
warnings.filterwarnings("ignore") # To suppress minor TF warnings

# ===============================================================================
# 1. Configuration and Data Path Setup
# ===============================================================================

# --- CONFIGURATION ---
# 🛑🛑🛑 IMPORTANT: CHANGE THIS PATH TO YOUR MAIN DATASET FOLDER 🛑🛑🛑
DATASET_PATH = '/Plant_Disease_Dataset/'  
IMAGE_SIZE = 128
BATCH_SIZE = 32
CHANNELS = 3          # 3 for RGB images
EPOCHS = 25           
MODEL_NAME = 'plant_disease_classifier_final.h5'

# --- Path Check ---
if not os.path.exists(DATASET_PATH):
    print(f"🛑 Error: Dataset path not found at {DATASET_PATH}. Please update the DATASET_PATH variable.")
    exit()

# ===============================================================================
# 2. Data Preprocessing and Loading (Using Separate Folders)
# ===============================================================================

# 2.1. Data Generator for Training (with Augmentation)
train_datagen = ImageDataGenerator(
    rescale=1./255,             # Normalize pixel values [0-1]
    rotation_range=20,          
    width_shift_range=0.2,      
    height_shift_range=0.2,     
    shear_range=0.2,            
    zoom_range=0.2,             
    horizontal_flip=True,       
    fill_mode='nearest'         
)

# 2.2. Data Generator for Validation and Test (only Rescaling/Normalization)
# Augmentation is NOT applied to validation/test sets to measure true performance
test_val_datagen = ImageDataGenerator(rescale=1./255)


# --- Load Data Generators ---

print("--- Loading Training Data ---")
train_generator = train_datagen.flow_from_directory(
    os.path.join(DATASET_PATH, 'train'),
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical'   
)

print("--- Loading Validation Data ---")
validation_generator = test_val_datagen.flow_from_directory(
    os.path.join(DATASET_PATH, 'validation'),
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical'
)

print("--- Loading Test Data (for final evaluation) ---")
test_generator = test_val_datagen.flow_from_directory(
    os.path.join(DATASET_PATH, 'test'),
    target_size=(IMAGE_SIZE, IMAGE_SIZE),
    batch_size=BATCH_SIZE,
    class_mode='categorical',
    shuffle=False # IMPORTANT: Do not shuffle test data for proper evaluation metrics
)


NUM_CLASSES = len(train_generator.class_indices)
print(f"✅ Data Loaded. Total number of classes: {NUM_CLASSES}")

# ===============================================================================
# 3. Building the Convolutional Neural Network (CNN) Model
# ===============================================================================

model = Sequential([
    # Layer 1: Conv -> MaxPool
    Conv2D(32, (3, 3), activation='relu', input_shape=(IMAGE_SIZE, IMAGE_SIZE, CHANNELS)),
    MaxPooling2D(pool_size=(2, 2)),

    # Layer 2: Conv -> MaxPool
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    
    # Layer 3: Conv -> MaxPool
    Conv2D(128, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    
    # Fully Connected Layers
    Flatten(),
    Dense(512, activation='relu'),
    Dropout(0.5), # Regularization
    Dense(NUM_CLASSES, activation='softmax') # Output layer
])

# Compile the model
model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

print("\n--- CNN Model Summary ---")
model.summary()

# ===============================================================================
# 4. Training and Final Evaluation
# ===============================================================================

print("\n--- Starting Model Training ---")
history = model.fit(
    train_generator,
    steps_per_epoch=train_generator.samples // BATCH_SIZE,
    epochs=EPOCHS,
    validation_data=validation_generator,
    validation_steps=validation_generator.samples // BATCH_SIZE
)

print("✅ Training Finished.")

# 4.1. Final Evaluation on the unseen Test Data
print("\n--- Evaluating Model on Test Data ---")
test_loss, test_acc = model.evaluate(test_generator)
print(f"Final Test Loss: {test_loss:.4f}")
print(f"Final Test Accuracy: {test_acc:.4f} 🔥")


# 4.2. Saving the model
model.save(MODEL_NAME)
print(f"\n✅ Model saved as: {MODEL_NAME}")


# 4.3. Plotting the Training History
plt.figure(figsize=(12, 5))

# Plot 1: Accuracy
plt.subplot(1, 2, 1)
plt.plot(history.history['accuracy'], label='Training Accuracy')
plt.plot(history.history['val_accuracy'], label='Validation Accuracy')
plt.title('Training and Validation Accuracy')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.legend()
plt.grid(True)

# Plot 2: Loss
plt.subplot(1, 2, 2)
plt.plot(history.history['loss'], label='Training Loss')
plt.plot(history.history['val_loss'], label='Validation Loss')
plt.title('Training and Validation Loss')
plt.xlabel('Epoch')
plt.ylabel('Loss')
plt.legend()
plt.grid(True)

plt.show()

#-------------------------------------------------------------------------------
# END OF CODE
#-------------------------------------------------------------------------------