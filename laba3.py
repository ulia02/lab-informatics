import random
import time


STATES = ['RED', 'YELLOW', 'GREEN_BLINK', 'GREEN']
EVENTS = ['TICK', 'PRESS']

MOORE_OUTPUTS = {
    'RED': 'Горит красный',
    'YELLOW': 'Горит желтый',
    'GREEN_BLINK': 'Мигает зеленый',
    'GREEN': 'Горит зеленый'
}

TRANSITIONS = {
    ('RED', 'TICK'): 'YELLOW',
    ('RED', 'PRESS'): 'GREEN_BLINK',
    ('YELLOW', 'TICK'): 'GREEN',
    ('YELLOW', 'PRESS'): 'GREEN_BLINK',
    ('GREEN_BLINK', 'TICK'): 'GREEN',
    ('GREEN_BLINK', 'PRESS'): 'GREEN_BLINK',
    ('GREEN', 'TICK'): 'RED',
    ('GREEN', 'PRESS'): 'GREEN'
}


class MooreMachine:

  def __init__(self, transitions, outputs, start_state):
    self.transitions = transitions
    self.outputs = outputs
    self.state = start_state

  def step(self, event):
    pair = (self.state, event)
    if pair in self.transitions:
      self.state = self.transitions[pair]

  def get_output(self):
    return self.outputs[self.state]



MEALY_TRANSITIONS = {}
for (state, event), next_state in TRANSITIONS.items():
  if event == 'PRESS' and state != 'GREEN':
    action = 'Мигает, затем горит зеленый'
  else:
    action = MOORE_OUTPUTS[next_state]
  MEALY_TRANSITIONS[(state, event)] = (next_state, action)


class MealyMachine:

  def __init__(self, transitions, start_state):
    self.transitions = transitions
    self.state = start_state

  def process(self, event):
    pair = (self.state, event)
    if pair in self.transitions:
      next_state, action = self.transitions[pair]
      self.state = next_state
      return action
    return None



random.seed(42)
sequence = [random.choice(EVENTS) for i in range(10000)]

moore = MooreMachine(TRANSITIONS, MOORE_OUTPUTS, 'RED')
start = time.perf_counter()
for event in sequence:
  moore.step(event)
  moore.get_output()
moore_time = time.perf_counter() - start

mealy = MealyMachine(MEALY_TRANSITIONS, 'RED')
start = time.perf_counter()
for event in sequence:
  mealy.process(event)
mealy_time = time.perf_counter() - start

print(f'Время Мура: {moore_time:.6f} сек')
print(f'Время Мили: {mealy_time:.6f} сек')

if moore_time < mealy_time:
  print('Быстрее сработал автомат Мура')
else:
  print('Быстрее сработал автомат Мили')


MARKOV_RULES = [
    ('#RED:TICK', 'Горит желтый -> #YELLOW:'),
    ('#YELLOW:TICK', 'Горит зеленый -> #GREEN:'),
    ('#GREEN_BLINK:TICK', 'Горит зеленый -> #GREEN:'),
    ('#GREEN:TICK', 'Горит красный -> #RED:'),
    ('#RED:PRESS', 'Мигает зеленый -> #GREEN_BLINK:'),
    ('#YELLOW:PRESS', 'Мигает зеленый -> #GREEN_BLINK:'),
    ('#GREEN_BLINK:PRESS', 'Мигает зеленый -> #GREEN_BLINK:'),
    ('#GREEN:PRESS', 'Горит зеленый -> #GREEN:'),
    ('#RED:', ''),
    ('#YELLOW:', ''),
    ('#GREEN_BLINK:', ''),
    ('#GREEN:', '')
]


def markov_traffic_light(text, rules):
  while True:
    changed = False
    for left, right in rules:
      if left in text:
        text = text.replace(left, right, 1)
        changed = True
        break
    if not changed:
      break
  return text


input_str = '#RED:TICKTICKPRESSTICK'
result = markov_traffic_light(input_str, MARKOV_RULES)
print('Марков вход:', input_str)
print('Марков выход:', result)
