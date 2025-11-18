import keras
import tensorflow as tf
keras=tf.keras
import visualkeras

#from tensorflow import keras
from keras.models import Sequential
from keras.layers import Input, Conv2D, Dense, Flatten, Dropout
from keras.layers import GlobalMaxPooling2D, MaxPooling2D
from keras.models import Model
from keras import regularizers, optimizers

model=Sequential()
model.add(Conv2D(64,(4,4), input_shape=(32,32,3), activation='relu', padding='same'))
model.add(MaxPooling2D(pool_size=(2,2)))
model.add(Conv2D(128,(4,4), input_shape=(32,32,3), activation='relu', padding='same'))
model.add(MaxPooling2D(pool_size=(2,2)))

model.summary()