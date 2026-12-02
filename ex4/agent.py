"""
Code for Winter 2026/27 Assignment Sheet 4. Fill in the marked TODOs and submit this file.
!DO NOT change other code or the method signatures!
"""
from abstract_agent import AbstractAgent
from abstract_agent import Action
from random import random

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
        # We can be a bit mean in short rounds
        if total_rounds == 10 and random() < 0.3:
            return Action.DEFECT
        # CAPRI is a memory-three strategy. Treat rounds before the start as
        # mutual cooperation so that play starts cooperatively.
        recent = [(Action.COOPERATE, Action.COOPERATE)] * 3 + history[-3:]
        recent = recent[-3:]
        own = ''.join('c' if mine == Action.COOPERATE else 'd' for mine, _ in recent)
        other = ''.join('c' if theirs == Action.COOPERATE else 'd' for _, theirs in recent)

        # Rules 1, 2, 3 (after punishment), and 4 of CAPRI. Rule 3
        # prescribes defection at (ccc, ccd); all remaining states also defect.
        cooperate = {
            ('ccc', 'ccc'),
            ('ccd', 'ccc'), ('cdc', 'ccd'), ('dcc', 'cdc'), ('ccc', 'dcc'),
            ('ccd', 'cdc'), ('cdc', 'dcc'), ('dcc', 'ccc'),
            ('ddd', 'ddc'), ('ddc', 'dcc'), ('ddc', 'ddd'),
            ('dcc', 'ddc'), ('ddc', 'ddc'), ('dcc', 'dcc'),
        }
        return Action.COOPERATE if (own, other) in cooperate else Action.DEFECT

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
        # trust no one
        return Action.DEFECT
