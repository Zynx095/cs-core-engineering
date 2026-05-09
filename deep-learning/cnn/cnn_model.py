import tensorflow as tf

model = tf.keras.Sequential([

    tf.keras.layers.Conv2D(
        32,
        (3,3),
        activation='relu',
        input_shape=(28,28,1)
    ),

    tf.keras.layers.Flatten(),

    tf.keras.layers.Dense(
        10,
        activation='softmax'
    )
])

print("CNN Model Created")