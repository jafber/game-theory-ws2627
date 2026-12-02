"""
Simulation of the competition. You do not need to submit this file and may change it.
"""
import importlib
import itertools
import logging
import random
from dataclasses import dataclass
from pathlib import Path

import numpy as np

import agent
import dummy_agent
from abstract_agent import AbstractAgent, Action
import plotting

PAYOFFS: dict[tuple[Action, Action], tuple[int, int]] = {
    (Action.COOPERATE, Action.COOPERATE): (3, 3),
    (Action.COOPERATE, Action.DEFECT): (0, 5),
    (Action.DEFECT, Action.COOPERATE): (5, 0),
    (Action.DEFECT, Action.DEFECT): (1, 1),
}
repetitions = 5
rounds_set = [10, 500, 10000]


@dataclass
class RoundRecord:
    agent: str
    opponent: str
    T: int
    repetition: int
    round_idx: int
    action: Action
    was_noisy: bool  # action of agent for this round is reported wrongly to opponent


def get_agents_from_path() -> list[AbstractAgent]:
    agents = []
    submissions_path = Path("submissions")

    for group_dir in submissions_path.iterdir():
        agent_file = group_dir / "agent.py"
        if agent_file.exists():
            module_name = f"{group_dir.name}_agent"
            spec = importlib.util.spec_from_file_location(module_name, agent_file)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            try:
                agent_instance = module.Agent(group_dir.name.split('_', 1)[0])
                agents.append(agent_instance)
            except Exception as e:
                logging.error(f"Failed to load Agent from {agent_file}: {e}")

    agent_ids = [a.agent_id for a in agents]
    if len(agent_ids) != len(set(agent_ids)):
        raise ValueError("Duplicate agent IDs found.")

    return agents


def get_agents() -> list[AbstractAgent]:
    return [agent.Agent("Your Agent"),
            dummy_agent.Agent("Dummy Agent"),
            dummy_agent.AlwaysC("Always cooperate"),
            dummy_agent.AlwaysD("Always defect"),
            dummy_agent.TFT("Tit for tat"),
            dummy_agent.SoftMajo("Soft majority"),
            dummy_agent.CAPRI10("CAPRI with 10% random defect"),
            dummy_agent.CAPRI30("CAPRI with 30% random defect"),
            dummy_agent.CAPRI50("CAPRI with 50% random defect"),
            ]


############### SIMULATION CODE ###############################
def swap_history(history: list[tuple[Action, Action]]) -> list[tuple[Action, Action]]:
    return [(a, b) for (b, a) in history]


def flip_action(action: Action, flip_prob: float = 0.1) -> Action:
    if random.random() < flip_prob:
        return Action.DEFECT if action == Action.COOPERATE else Action.COOPERATE
    return action


def compute_defect_ratio(recs):
    total = len(recs)
    defects = sum(1 for r in recs if r.action == Action.DEFECT)
    return defects / total if total else 0.0


class Competition:
    def __init__(self):
        """
        Initializes the competition.
        """
        self.agents: list[
            AbstractAgent] = get_agents()  # TODO: @Niclas: Student agents in submissions/<GROUP_Name>/agent.py -> use get_agents_from_path
        logging.info(f"Competition started with {len(self.agents)} agents")
        self.scores: dict[str, float] = {a.agent_id: 0.0 for a in self.agents}
        self.temp_scores: dict[str, float] = {a.agent_id: 0.0 for a in self.agents}  # Scores since last log

        self.rounds: list[RoundRecord] = []
        self.temp_rounds: list[RoundRecord] = []

    def log_action(self, agent_id: str, opponent_id: str, T: int, repetition: int, round_idx: int, action: Action,
                   was_noisy: bool = False):
        record = RoundRecord(agent=agent_id,
                             opponent=opponent_id,
                             T=T,
                             repetition=repetition,
                             round_idx=round_idx,
                             action=action, was_noisy=was_noisy)
        self.rounds.append(record)
        self.temp_rounds.append(record)

    def run_basic(self):
        logging.info(f"Starting competition non-noisy with {len(self.agents)} agents")
        for T in rounds_set:
            for player_1, player_2 in itertools.combinations(self.agents, 2):
                for _rep in range(repetitions):
                    history = []
                    total_u1 = 0.0
                    total_u2 = 0.0

                    for _round in range(T):
                        action_1 = player_1.get_action_ipd(T, history)
                        self.log_action(agent_id=player_1.agent_id, opponent_id=player_2.agent_id, T=T,
                                        repetition=_rep, round_idx=_round, action=action_1)
                        action_2 = player_2.get_action_ipd(T, swap_history(history))
                        self.log_action(agent_id=player_2.agent_id, opponent_id=player_1.agent_id, T=T,
                                        repetition=_rep, round_idx=_round, action=action_2)
                        u1, u2 = PAYOFFS[(action_1, action_2)]
                        total_u1 += u1
                        total_u2 += u2

                        history.append((action_1, action_2))
                        if len(history) > 5:
                            history.pop(0)

                    avg1 = total_u1 / T
                    avg2 = total_u2 / T

                    self.scores[player_1.agent_id] += avg1
                    self.scores[player_2.agent_id] += avg2
                    self.temp_scores[player_1.agent_id] += avg1
                    self.temp_scores[player_2.agent_id] += avg2

            logging.info(f"Ran competition for {T} stages:")
            self.log_results()

    def run_noisy(self):
        logging.info(f"Starting noisy competition with {len(self.agents)} agents...")
        noise_prob = 0.1  # 10% chance of flipping the observed action

        for T in rounds_set:
            for player_1, player_2 in itertools.combinations(self.agents, 2):
                for _rep in range(repetitions):
                    observed_history_1 = []
                    observed_history_2 = []
                    total_u1 = 0.0
                    total_u2 = 0.0

                    for _round in range(T):
                        action_1 = player_1.get_action_ipd_noisy(T, observed_history_1)

                        action_2 = player_2.get_action_ipd_noisy(T, observed_history_2)

                        u1, u2 = PAYOFFS[(action_1, action_2)]
                        total_u1 += u1
                        total_u2 += u2

                        seen_by_1 = flip_action(action_2, noise_prob)
                        observed_history_1.append((action_1, seen_by_1))
                        if len(observed_history_1) > 5:
                            observed_history_1.pop(0)

                        seen_by_2 = flip_action(action_1, noise_prob)
                        observed_history_2.append((action_2, seen_by_2))
                        if len(observed_history_2) > 5:
                            observed_history_2.pop(0)

                        self.log_action(agent_id=player_1.agent_id, opponent_id=player_2.agent_id, T=T,
                                        repetition=_rep, round_idx=_round, action=action_1,
                                        was_noisy=(seen_by_2 != action_1))
                        self.log_action(agent_id=player_2.agent_id, opponent_id=player_1.agent_id, T=T,
                                        repetition=_rep,
                                        round_idx=_round, action=action_2, was_noisy=(seen_by_1 != action_2))

                    avg1 = total_u1 / T
                    avg2 = total_u2 / T

                    self.scores[player_1.agent_id] += avg1
                    self.scores[player_2.agent_id] += avg2
                    self.temp_scores[player_1.agent_id] += avg1
                    self.temp_scores[player_2.agent_id] += avg2

            logging.info(f"Ran competition for {T} stages:")
            self.log_results()

    def log_results(self):
        logging.info("Scores and data since last log (Sorted):")
        for i, a in enumerate(
                sorted(self.agents, key=lambda ag: self.temp_scores[ag.agent_id], reverse=True),
                start=1
        ):
            recs = [r for r in self.temp_rounds if r.agent == a.agent_id]
            ratio = compute_defect_ratio(recs)
            logging.info(f"{i}. {a.agent_id}: {self.temp_scores[a.agent_id]:.2f} | Temp Defect Ratio: {ratio:.2f}")

        self.temp_scores = {a.agent_id: 0.0 for a in self.agents}
        self.temp_rounds = []

        logging.info("Total Scores and data (Sorted):")
        for i, a in enumerate(
                sorted(self.agents, key=lambda ag: self.scores[ag.agent_id], reverse=True),
                start=1
        ):
            recs = [r for r in self.rounds if r.agent == a.agent_id]
            ratio = compute_defect_ratio(recs)
            logging.info(f"{i}. {a.agent_id}: {self.scores[a.agent_id]:.2f} | Total Defect Ratio: {ratio:.2f}")

    def reset(self):
        logging.info(f"Resetting data and scores \n\n")
        self.scores = {a.agent_id: 0.0 for a in self.agents}
        self.temp_scores = {a.agent_id: 0.0 for a in self.agents}
        self.rounds = []
        self.temp_rounds = []

    def plot_all(self, is_noisy=False):
        agents = [a.agent_id for a in self.agents]

        # Defect ratio plots
        for agent_id in agents:
            for T in rounds_set:
                plotting.plot_defect_ratio(self.rounds, agent_id, T, is_noisy=is_noisy)

        # Interaction plots
        for agent_id in agents:
            for opponent_id in agents:
                if opponent_id == agent_id:
                    continue
                for T in rounds_set:
                    for rep in range(repetitions):
                        plotting.plot_interaction(self.rounds, agent_id, opponent_id, T, rep, is_noisy=is_noisy)
                        plotting.plot_interaction(self.rounds, opponent_id, agent_id, T, rep, is_noisy=is_noisy)


if __name__ == "__main__":
    random.seed(121904315)  # We will change this in the actual competition.

    logging.basicConfig(filename='competition_log.txt', level=logging.INFO,
                        format='%(message)s', filemode="w")  # Change logging level to DEBUG for full output.

    competition = Competition()

    # Non-noisy variant
    competition.run_basic()
    competition.plot_all()
    competition.reset()

    # Noisy variant
    competition.run_noisy()
    competition.plot_all(is_noisy=True)
    competition.reset()
