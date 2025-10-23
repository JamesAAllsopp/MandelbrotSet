# Mandelbrot Set

Author: James Allsopp

The aim of this is to create a python project to display the Mandelbrot set. But what is the Mandelbrot Set? This is a mathematical construct tha
t was discovered over 50 years ago by the famous mathematician Benoit Mandelbrot. There are a special type of numbers that are made up of two num
bers. He discovered that if you multiply these by themselves in a certain way and add that to itself, even two numbers that are very close to each can behave very diffe
rently.


## Let's code

First thing you're going to need to do is to move to the Mandelbrot set directory; you might already be there if you're reading this file in a te
xt editor.

```
cd MandelbrotSet
```

Next, we need to check the version of Python you're using; running the command

```
python -V
```

should return something like

```
Python 3.9.21

```

This is going to be a Python project, so the first thing we're going to do have to do is to create a "Virtual Environment". We can do in a consol
e with these commands;

```
python -m venv env
source env/bin/activate
```

This puts us in a virtual environment where we can install packages without having any effect on the rest of the computer we're working on. It al
so means we don't have to have any elevated privileges. This uses the virtual environment python module, venv, to create a directory in our user
directory called env. We then run a script in this env directory called activate to start the virtual environment.  

This is going to have a Graphical User Interface (GUI), so we're going to need to install a library for programming with a virtual environment. T
he library we'll use is the sixth version of the QT library for Python, which is PyQT6. We're also going to PyTest, so after a little bit of setu
p, we can automatically test our code. To make sure the maths runs as fast as possible, we're going to use the numpy library. The command for thi
s is;

```
python -m pip pyqt6 pytest numpy
```

In this command, we used the pip module, which is short for 'Python Install Package'. These are installed from a free repository on the internet
called PyPI.

This might also install a lot of other packages these packages need. These are called 'dependencies'.

We can write these packages to a file so it's easier for other people to work out what dependencies this project requires.

```
python -m pip freeze > requirements.txt # check this
```

Next, we're going to create two modules of our own. One of these will do all the calculations needed for the Mandelbrot Set, the  other will disp
lay this data on a screen and take input from the user. This separation is a very common way of writing computer programs as we can then use the
same code is a different situation, for instance, we can use the mathematical code to produce an image we can use in a web page.
