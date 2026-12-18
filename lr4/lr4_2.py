#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 23:59:30 2026

@author: user
"""
def animal_sound(animal):
    print(animal.speak())
    
dog = Dog("Bobik")
cat = Cat("Murzik")

animal_sound(dog)
animal_sound(cat)  