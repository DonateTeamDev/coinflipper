# New module: coinflipper

[![github: repository](https://www.freewebtools.com/api/badge/label-value-fe7d37.svg?label=github&value=repository&style=flat&labelColor=555)](https://github.com/DonateTeamDev/coinflipper)
[![python: 3.10+](https://www.freewebtools.com/api/badge/label-value-007ec6.svg?label=python&value=3.10%2B&style=flat&labelColor=555)](https://pypi.org/project/coinflipper/)

## This is my module, which I almost didn't vibe-code.

## 1. What it can do

### 1.1 It can flip a coin
### 1.2 You can check how many heads or tails have been flipped in total
### 1.3 There is a function to create a new coin

## 2. Installation

## Type this in cmd/bash:
```bash
pip install coinflipper
```
## 3. Usage

## First, import it:
```python
import coinflipper
```
## Important!
## If you here, the own language is Russian, to change language, do this:
```python
coinflipper.lang("eng/ru")
```

## To flip a coin, do this:
```python
coin_name = coinflipper.new_coin("Name") # creating our coin
coin_name.flip() # flip it
```
## To show the coin's statistics, do this:
```python
print(coin_name.stats())
```
## Example output:
```
'Heads: 1, tails: 0'
```
## To show the coin's name, do this:
```python
print(coin_name.name)
```
## To find out how many times it landed on heads, do this:
```python
print(coin_name.heads)
```
## To find out how many times it landed on tails, do this:
```python
print(coin_name.tails)
```
## If you want to save them to variables, do this:
```python
a = coin_name.heads # heads
b = coin_name.tails # tails
```
## To change the language, do this:
```python
coinflipper.lang("ru/eng")
# if you enter a wrong one:
coinflipper.lang("klingai")
klingai (maybe fake) isn't implemented in coinflipper.
```
## To check current version, do this:
```python
coinflipper.version()
```
## Service functions (not recommended to touch):
```python
coinflipper.file
# or
coinflipper.file.coin
```