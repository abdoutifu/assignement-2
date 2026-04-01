from agent import Agent
from oxono import Game
import random
import math
class AI_Agent(Agent):
    def __init__(self, player):
        super().__init__(player)
    def act(self, state, remaining_time):
        #if Game.is_terminal == true
        #then we check Game.utility to check if we won or not
        
# %%ALPHA BETA SEARCH
        

        def alpha_beta_search(self,state,remaining_time,depth_limit):
            value,move,n = max_value(state,-1e7,1e7,depth_limit)  
            if move is None:
                print("took a random move")
                move = random.choice(list(Game.actions(state)))
            else:
                print("alpha_beta move")
            return move
        
        def max_value(state,alpha,beta,depth):
            print(depth)
            if Game.is_terminal(state):
                return Game.utility(state, self.player),None,depth
            v =-math.inf
            move = None
            
            if depth<=0:
                return 0, None,depth
            
            for a in Game.actions(state):
                successor = state.copy()
                Game.apply(successor, a)
                v2,a2,_ = min_value(successor,alpha,beta,depth-1)
                if v2>v:
                    v,move = v2,a
                    alpha = max(alpha,v)
                if v>=beta:
                    return v,move,depth
            return v,move,depth
        
        def min_value(state,alpha,beta,depth):
            print(depth)
            if Game.is_terminal(state):
                return Game.utility(state, self.player),None,depth
            v = math.inf
            move = None
            
            if depth<=0:
                return 0, None,depth
            
            for a in Game.actions(state):
                successor = state.copy()
                Game.apply(successor, a)
                v2,a2,_ = max_value(successor,alpha,beta,depth-1)
                if v2<v:
                    v,move = v2,a
                    beta = min(beta,v)
                if v<=alpha:
                    return v,move,depth
            return v,move,depth
        
# %% MONTE CARLO SEARCH
        

        def select(node): 
        #we are looking for a node that is a leaf OR that finishes already the game
             while not node.is_terminal(): #while the node finished the game 
                if not node.is_fully_expanded(): #if we are at the end of the tree
                    return expand(node) #we return the child node of the end of this npde
                else:
                # Move to the child with the highest UCB score
                    node = max(node.children, key=lambda c: c.upper_confidence_trees())
             return node
         
        def expand(leaf): #we take the leaf and we make the next node of the next action
            action = leaf.untried_actions.pop() #we take the 1st untried action of the list
            next_state = leaf.state.copy() 
            Game.apply(next_state, action)
            child_node = MCTSNode(next_state,leaf,action)
            leaf.children.append(child_node) 
            return child_node
            
        def simulate(child,player_id):
            #we simulate the game till the end randomly
            temp_state = child.state.copy()
            while not Game.is_terminal(temp_state):
                actions = list(Game.actions(temp_state))
                Game.apply(temp_state, random.choice(actions))
            return Game.utility(temp_state, player_id)
            
        def back_propagate(result,child): #we update everything by going up the tree
            while child is not None:
                child.visits+=1
                child.value += result
                child = child.parent
            

        def monte_carlo_tree_search(self,state,remaining_time, iterations = 1000):
            tree = MCTSNode(state)
            player_id = Game.to_move(state)
            for _ in range(iterations):
                leaf = select(tree)
                result = simulate(leaf,player_id)
                back_propagate(result,leaf)
                
            # Return the move of the child that was visited the most
            best_child = max(tree.children, key=lambda c: c.visits)
            return best_child.move
        
        
        #move = alpha_beta_search(self,state,remaining_time,depth_limit=6)
        move = monte_carlo_tree_search(self,state,remaining_time,iterations=1000)
        return move
# %% MONTE CARLO NODE


class MCTSNode:
    def __init__(self, state, parent=None, move=None):
        self.state = state
        self.parent = parent #the top of the tree
        self.move = move  # The move that led to this state
        self.children = [] #all the children possible
        self.visits = 0 #how many times this node has been visited
        self.value = 0.0 #the total value of the all the possible results taken through this node
        self.untried_actions = list(Game.actions(state)) # Store untried actions for expansion on this node

    def upper_confidence_trees(self, confidence_measure=math.sqrt(2)):
        if self.visits == 0: #if we haven't visited any leaves
            return math.inf
        #Q_t(a) : average gain = value_gained_total / nb of experiments
        return (self.value / self.visits) + confidence_measure * math.sqrt(math.log(self.parent.visits) / self.visits)

    def is_fully_expanded(self): #if we visited all the actions
        return len(self.untried_actions) == 0

    def is_terminal(self):
        return Game.is_terminal(self.state)
        
