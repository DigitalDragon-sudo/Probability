import random
def pick_ball_experiment():
	# defining our balls as lists
	balls = ['Blue', 'Red', 'Green', 'Yellow']
	# "flipping" coins randomly
	result = random.choice(balls)
	#Finding the probability 
	probaility = balls.count('Red')/len(balls)
	print("Probability of Picking Red Ball is:", probaility)
	# checking if red ball was picked
	if result == 'Red':
		return 'Red Ball was Picked'
	else:
		return 'Better Luck Next Time'
		
res = pick_ball_experiment()
print(res)	