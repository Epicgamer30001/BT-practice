from time import sleep
from py_trees.behaviour import Behaviour  #Action or COndition node
from py_trees.common import Status         #success, fail, running
from py_trees.composites import Sequence   #sequence node
from py_trees import logging as log_tree   


class Action(Behaviour):
    def __init__(self,name,max_attempt_count=1):
        super(Action,self).__init__(name)
        self.max_attempt_count = max_attempt_count
        self.attempt_count = max_attempt_count

    def setup(self):
        self.logger.debug(f"Action::setup {self.name}")
    
    def initialise(self):
        self.attempt_count = self.max_attempt_count
        self.logger.debug(f"Action::init {self.name}")
    
    def update(self):
        self.attempt_count -= 1
        self.logger.debug(f"Action::update {self.name}")
        sleep(1)
        if self.attempt_count == 0:
            return Status.SUCCESS
        
        return Status.RUNNING


    def terminate(self,new_status):
        self.logger.debug(f"Action::terminate {self.name} to {new_status}")



class Condition(Behaviour):
    def __init__(self, name):
        super(Condition,self).__init__(name)

    def setup(self):
        self.logger.debug(f"Action::setup {self.name}")

    def initialise(self):
        self.logger.debug(f"Action::init {self.name}")

    def update(self):
        self.logger.debug(f"Action::terminate {self.name}")
        sleep(1)
        return Status.SUCCESS

    def terminate(self,new_status):
        self.logger.debug(f"Action::terminate {self.name} to {new_status}")



def make_bt():
    root = Sequence(name="sequence", memory = True)

    check_battery = Condition("check_battery")
    open_gripper = Action("open_gripper", 2)
    approach_object = Action("approach_object", 5)
    close_gripper = Action("close_gripper", 3)

    
    root.add_children(
        [
            check_battery,
            open_gripper,
            approach_object,
            close_gripper
        ]
    )
    return root


if __name__ == "__main__":
    log_tree.level = log_tree.Level.DEBUG
    tree = make_bt()

    for i in range(10):
        try:
            print("New Tick")
            tree.tick_once()
            sleep(1)
        except KeyboardInterrupt:
            break

