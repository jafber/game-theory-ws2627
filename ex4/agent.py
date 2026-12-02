"""
Code for Winter 2026/27 Assignment Sheet 4. Fill in the marked TODOs and submit this file.
!DO NOT change other code or the method signatures!
"""
from abstract_agent import AbstractAgent
from abstract_agent import Action


# TODO: You may add imports here. Apart from standard library packages, you may use pandas, scipy and numpy.

class Agent(AbstractAgent):
    @staticmethod
    def get_action_ipd(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        """
        Exercise 1. Given the total number of rounds and the history over the previous at most five rounds, return the
        action that your agent takes.
        :param total_rounds: Total number of rounds T.
        :param history: List of length 0 to 5. Each entry is a tuple containing two actions, where the first element of
        the tuple is the action taken by your agent, and the second element of the tuple is the action taken by the opponent.
        The elements in the list are ordered chronologically, so the last element contains the actions from the previous round.
        :return: Action that your agent takes, see enum abstract_agent.Action.
        """
        # TODO Implement Ex 1 here
        return Action.DEFECT

    @staticmethod
    def get_action_ipd_noisy(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        """
        Exercise 2. Given the total number of rounds and the history over the previous at most five rounds, return the
        action that your agent takes. Only the opponent's actions are subject to observation noise.
        :param total_rounds: Total number of rounds T.
        :param history: List of length 0 to 5. Each entry is a tuple containing two actions, where the first element of
        the tuple is the action taken by your agent, and the second element of the tuple is the action taken by the opponent.
        The elements in the list are ordered chronologically, so the last element contains the actions from the previous round.
        :return: Action that your agent takes, see enum abstract_agent.Action.
        """
        # TODO Implement Ex 2 here
        return Action.DEFECT
