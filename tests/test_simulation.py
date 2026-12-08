from engine.simulation import Simulation

def test_simulation_initial_state():
    sim = Simulation(rows=5 , cols=5)

    assert sim.generation == 0
    assert sim.get_population() == 0 

def test_randomize():
    sim = Simulation(rows=10 , cols=10)
    sim.randomize(probability=1.0)
    assert sim.get_population() == 100

def test_reset():
    sim = Simulation(rows=5 , cols=5)
    sim.randomize(probability=1.0)
    sim.reset()

    assert sim.get_population() == 0 
    assert sim.generation == 0 

def test_generation_increases():
    sim = Simulation(rows=5 , cols=5)
    sim.step()
    assert sim.generation == 1 