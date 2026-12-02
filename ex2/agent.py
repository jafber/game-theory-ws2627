"""
Code for Exercise 2. Fill in the marked TODOs in the methods and submit this file.
!DO NOT change other code or the method signatures!
"""
from abstract_agent import AbstractAgent
from math import floor
#TODO: You may add imports here. Apart from standard library packages, you may use pandas, scipy and numpy.

class Agent(AbstractAgent):

    def get_payment_basic(self, alpha: float, budget:float) -> float:
        """
        Exercise 1 a): Given the pay-off factor alpha and your agent's budget,
        return the payment that your agent contributes.
        :param alpha: Pay-off factor.
        :param budget: Budget that your agent is given.
        :return: The payment that your agent contributes.
        """

        return 0

    def get_payment_basic_subgroups(self, alpha: float, budget: float, subgroup_size: int,
                                    total_player_count: int) -> float:
        """
        Exercise 1 b): Given the pay-off factor alpha and your agent's budget,
        return the payment that your agent contributes. Your agent now competes in subgroups, we give you the size as an
        additional parameter.
        :param alpha: Pay-off factor.
        :param budget: Budget that your agent is given.
        :param subgroup_size: The number of players in the current subgroup (including your agent).
        :param total_player_count: The total numbers of players (including your agent).
        :return: The payment that your agent contributes
        """

        return budget if alpha - 1 > subgroup_size * alpha / total_player_count else 0

    def get_payment_punishment(self, alpha: float, beta:float, budget:float, subgroup_size: int, total_player_count: int) -> float:
        """
        Exercise 2: Given the pay-off factor alpha, the punishment factor beta, and your agent's budget,
        return the payment that your agent contributes.
        :param alpha: Pay-off factor.
        :param beta: Punishment factor.
        :param budget: Budget that your agent is given.
        :param subgroup_size: The number of players in the current subgroup (including your agent).
        :param total_player_count: The total numbers of players (including your agent).
        :return: The payment that your agent contributes.
        """

        margin_ua_no_punishment = alpha - 1
        margin_ua_with_punishment = alpha - 1 + (subgroup_size - 1) * beta / subgroup_size
        margin_u_avg = (subgroup_size / total_player_count) * (alpha - beta / (2 * subgroup_size))

        if margin_ua_with_punishment < margin_u_avg:
            return 0
        elif margin_u_avg < margin_ua_no_punishment:
            return budget
        else:
            return 0.5 * budget

    def get_payment_discrete(self, alpha: float, budget:float, cost:float, subgroup_size: int, total_player_count: int) -> float:
        """
        Exercise 3: Discrete Setting. Given the pay-off factor alpha, the cost of the project, the number of players,
        and your agent's budget, return the payment that your agent contributes.
        :param alpha: Pay-off factor.
        :param budget: Budget that your agent is given.
        :param cost: Cost for one unit of the discrete public project.
        :param subgroup_size: The number of players in the current subgroup (including your agent).
        :param total_player_count: The total numbers of players (including your agent).
        :return: The payment that your agent contributes.
        """

        max_affordable_purchase = floor(budget / cost) * cost
        return max_affordable_purchase if alpha - 1 > subgroup_size * alpha / total_player_count else 0