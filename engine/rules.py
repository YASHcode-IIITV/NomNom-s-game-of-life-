def conway_rule(alive, neighbors):
    if alive and neighbors < 2: ## Underpopulation
        return 0 
    if alive and neighbors in (2,3): ## Survival 
        return 1 
    if alive and neighbors > 3: ## Overpopulation 
        return 0 
    if not alive and neighbors == 3: ## reproduction 
        return 1
    return 0 ## all other conditions 