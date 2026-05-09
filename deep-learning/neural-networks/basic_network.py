import tensorflow as tf

model = tf.keras.Sequential([

    tf.keras.layers.Dense(
        16,
        activation='relu'
    ),

    tf.keras.layers.Dense(1)
])

print("Neural Network Initialized")