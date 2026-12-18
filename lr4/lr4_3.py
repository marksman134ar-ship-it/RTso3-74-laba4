#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 23:59:30 2026

@author: user
"""
class Animal:
    def __init__(self,name):
        self.name = name
        
    def speak(self):
        return f"{self.name} makes a sound."
    
class Dog(Animal):
    def speak(self):
        return f"{self.name} barks."
    
class Cat(Animal):
    def speak(self):
        return f"{self.name} meows."

dog = Dog("Bobik")
cat = Cat("Murzik")

def animal_sound(animal):
    print(animal.speak())
    
animal_sound(dog)
animal_sound(cat)  