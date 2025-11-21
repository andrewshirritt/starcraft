from abc import ABC, abstractmethod

import sc2exercise_pb2

MARINE_TYPE = 48
REAPER_TYPE = 49
BANSHEE_TYPE = 55

def demo_action(unit_tag: int) -> sc2exercise_pb2.Action:
    """Default action for demonstration."""
    return sc2exercise_pb2.Action(
    action_type=sc2exercise_pb2.ActionType.ATTACK,
    unit_tag=unit_tag,
    target_point=sc2exercise_pb2.Point(x=16, y=16),
    timing=sc2exercise_pb2.Timing.NOW,
)

def formation(unit_tag: int, x: int, y:int) -> sc2exercise_pb2.Action:
    return sc2exercise_pb2.Action(
        action_type=sc2exercise_pb2.ActionType.MOVE,
        unit_tag=unit_tag,
        target_point=sc2exercise_pb2.Point(x=x, y=y),
        timing=sc2exercise_pb2.Timing.QUEUED,
    )

def attack(unit_tag: int, x: int, y:int)-> sc2exercise_pb2.Action:
    return sc2exercise_pb2.Action(
        action_type=sc2exercise_pb2.ActionType.ATTACK,
        unit_tag=unit_tag,
        target_point=sc2exercise_pb2.Point(x=x, y=y),
        timing=sc2exercise_pb2.Timing.NOW,
    )

def move_away(unit_tag: int, x: int, y:int)-> sc2exercise_pb2.Action:
    return sc2exercise_pb2.Action(
        action_type=sc2exercise_pb2.ActionType.MOVE,
        unit_tag=unit_tag,
        target_point=sc2exercise_pb2.Point(x=x, y=y),
        timing=sc2exercise_pb2.Timing.NOW,
    )

class Policy(ABC):
    """
    Policies implement the strategy pattern.
    TODO: Modify message send/receive.
    """

    def __init__(self, tag: int, unit_type: int):
        self.unit_tag = tag
        self.unit_type = unit_type
        self.unit_alive = True

    @abstractmethod
    def get_action(self, obs: sc2exercise_pb2.Observation) -> sc2exercise_pb2.Action:
        pass
    
    def get_message(self) -> sc2exercise_pb2.ChatMessage:
        return sc2exercise_pb2.ChatMessage(
            dest_tag=obs.friendly_units.tag
        )

class MarinePolicy(Policy):
    """Policy for (3) Marine units."""

    def __init__(self, tag: int, unit_type: int):
        super().__init__(tag, unit_type)
        self.state = "starting"

    def get_action(self, obs):
        enemy_unit = min(obs.enemy_units, key=lambda u: u.health, default=None)

        if enemy_unit:
            x = enemy_unit.x
            y = enemy_unit.y

        if self.state == "starting":
            self.state = "nil"
            return formation(self.unit_tag, 15, 15)
        
        elif self.state == "formed":
            self.state = "nil"
            return attack(self.unit_tag, x, y)

        else:
            return sc2exercise_pb2.Action(
        action_type=sc2exercise_pb2.ActionType.NO_OP,
        unit_tag=self.unit_tag,

        timing=sc2exercise_pb2.Timing.QUEUED,
    )


class ReaperPolicy(Policy):
    """Policy for (2) Reaper units."""

    def __init__(self, tag: int, unit_type: int):
        super().__init__(tag, unit_type)
        self.state = "starting"

    def get_action(self, obs):
        enemy_unit = min(obs.enemy_units, key=lambda u: u.health, default=None)
        
        if enemy_unit:
            x = enemy_unit.x
            y = enemy_unit.y

        if self.state == "starting":
            self.state = "nil"
            return formation(self.unit_tag, 15, 17)
        
        elif self.state == "formed":
            self.state = "nil"
            return attack(self.unit_tag, x, y)
        else:
            return sc2exercise_pb2.Action(
        action_type=sc2exercise_pb2.ActionType.NO_OP,
        unit_tag=self.unit_tag,

        timing=sc2exercise_pb2.Timing.QUEUED,
    )

class BansheePolicy(Policy):
    """Policy for (1) Banshee unit."""

    def __init__(self, tag: int, unit_type: int):
        super().__init__(tag, unit_type)
        self.state = "starting"

    def get_action(self, obs):
        enemy_unit = min(obs.enemy_units, key=lambda u: u.health, default=None)
        
        if enemy_unit:
            x = enemy_unit.x
            y = enemy_unit.y

        if self.state == "starting":
            self.state = "nil"
            return formation(self.unit_tag, 14, 15)
        
        elif self.state == "formed":
            self.state = "nil"
            return attack(self.unit_tag, x, y)
        else:
            return sc2exercise_pb2.Action(
        action_type=sc2exercise_pb2.ActionType.NO_OP,
        unit_tag=self.unit_tag,
        timing=sc2exercise_pb2.Timing.QUEUED,
    )