"""
Dummy Agent for the competition. You do not need to submit this file and may change it.
"""
import random
from abstract_agent import AbstractAgent
from abstract_agent import Action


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
        if random.random() < 0.5:
            return Action.DEFECT
        return Action.COOPERATE

    @staticmethod
    def get_action_ipd_noisy(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        """
        Exercise 2. Given the total number of rounds and the history over the previous at most five rounds, return the
        action that your agent takes. NOTE: In this round, the history is noisy, as explained on the ex sheet.
        :param total_rounds: Total number of rounds T.
        :param history: List of length 0 to 5. Each entry is a tuple containing two actions, where the first element of
        the tuple is the action taken by your agent, and the second element of the tuple is the action taken by the opponent.
        The elements in the list are ordered chronologically, so the last element contains the actions from the previous round.
        :return: Action that your agent takes, see enum abstract_agent.Action.
                """
        if random.random() < 0.5:
            return Action.DEFECT
        return Action.COOPERATE

class AlwaysC(AbstractAgent):
    @staticmethod
    def get_action_ipd(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        return Action.COOPERATE

    @staticmethod
    def get_action_ipd_noisy(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        return Action.COOPERATE

class AlwaysD(AbstractAgent):
    @staticmethod
    def get_action_ipd(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        return Action.DEFECT

    @staticmethod
    def get_action_ipd_noisy(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        return Action.DEFECT

class TFT(AbstractAgent):
    @staticmethod
    def get_action_ipd(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        if history:
            return history[-1][1]
        return Action.COOPERATE

    @staticmethod
    def get_action_ipd_noisy(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        if history:
            return history[-1][1]
        return Action.COOPERATE

class SoftMajo(AbstractAgent):
    @staticmethod
    def get_action_ipd(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        other_actions = [stage[1] for stage in history]
        other_actions = map(lambda a: 1 if a == Action.COOPERATE else -1, other_actions)
        if sum(other_actions) >= 0:
            return Action.COOPERATE
        return Action.DEFECT

    @staticmethod
    def get_action_ipd_noisy(total_rounds: int, history: list[tuple[Action, Action]]) -> Action:
        other_actions = [stage[1] for stage in history]
        other_actions = map(lambda a: 1 if a == Action.COOPERATE else -1, other_actions)
        if sum(other_actions) >= 0:
            return Action.COOPERATE
        return Action.DEFECT


class CAPRI30(AbstractAgent):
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
        if random.random() < 0.3:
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
        if random.random() < 0.3:
            return Action.DEFECT
        # TODO Implement Ex 2 here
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

class CAPRI50(AbstractAgent):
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
        if random.random() < 0.5:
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
        if random.random() < 0.5:
            return Action.DEFECT
        # TODO Implement Ex 2 here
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



class CAPRI10(AbstractAgent):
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
        if random.random() < 0.1:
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
        if random.random() < 0.1:
            return Action.DEFECT
        # TODO Implement Ex 2 here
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
