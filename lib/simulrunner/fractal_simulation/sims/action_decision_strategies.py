import random
from abc import ABC, abstractmethod

from lib.simulrunner.fractal_simulation.sims.other import Need, Want


class DecisionStrategy(ABC):
    @abstractmethod
    def decide(self, sim):
        pass


class DisabledDecisionStrategy:
    """
    These are not subclasses of DecisionStrategy.
    so they won't be picked up by the plugin finder
    """

class BasicNeedsStrategy(DecisionStrategy):
    def decide(self, sim):
        urgent_needs = sorted(sim.needs, key=lambda x: x.level, reverse=True)
        if urgent_needs[0].level > 80:
            print(f"{sim.name} is addressing their urgent need: {urgent_needs[0].name}")
            urgent_needs[0].level -= 20

class BalancedStrategy(DecisionStrategy):
    def decide(self, sim):
        urgent_needs = [need for need in sim.needs if need.level > 80]
        if urgent_needs:
            need = random.choice(urgent_needs)
            print(f"{sim.name} is urgently addressing their need: {need.name}")
            need.level -= 20
        elif sim.wants:
            want = random.choice(sim.wants)
            print(f"{sim.name} is pursuing their want: {want.description}")
            want.pursue()

class RandomStrategy(DecisionStrategy):
    def decide(self, sim):
        options = sim.needs + sim.wants
        choice = random.choice(options)
        if isinstance(choice, Need):
            print(f"{sim.name} randomly decides to address need: {choice.name}")
            choice.level -= 10
        else:
            print(f"{sim.name} randomly decides to pursue want: {choice.description}")
            choice.pursue()

class ProcrastinationStrategy(DecisionStrategy):
    def decide(self, sim):
        print(f"{sim.name} decides to procrastinate.")
        random_action = random.choice(['think', 'wander', 'nap'])
        print(f"{sim.name} is {random_action}ing instead of addressing needs or wants.")

class EfficiencyStrategy(DecisionStrategy):
    def decide(self, sim):
        if any(need.level > 90 for need in sim.needs):
            critical_need = max(sim.needs, key=lambda x: x.level)
            print(f"{sim.name} efficiently addresses their most critical need: {critical_need.name}")
            critical_need.level -= 30
        elif sim.goals:
            goal = sim.goals[0]  # Assuming goals are prioritized
            print(f"{sim.name} efficiently works towards their most important goal: {goal.objective}")
            goal.progress += 10

class GoalFocusedStrategy(DecisionStrategy):
    def decide(self, sim):
        if sim.goals:
            primary_goal = sim.goals[0]  # Assuming goals are sorted by priority
            print(f"{sim.name} is focused on achieving their goal: {primary_goal.objective}")
            primary_goal.progress += 5
            if primary_goal.progress >= 100:
                print(f"{sim.name} has achieved their goal: {primary_goal.objective}")
                sim.goals.remove(primary_goal)
        else:
            print(f"{sim.name} has no goals and just relaxes.")

class LeisurePriorityStrategy(DecisionStrategy):
    def decide(self, sim):
        leisure_activities = [want for want in sim.wants if 'leisure' in want.description.lower()]
        if leisure_activities:
            activity = random.choice(leisure_activities)
            print(f"{sim.name} prioritizes leisure: {activity.description}")
            activity.pursue()
        else:
            print(f"{sim.name} has no leisure activities to pursue and feels bored.")

class HealthFocusStrategy(DecisionStrategy):
    def decide(self, sim):
        health_needs = [need for need in sim.needs if need.name == 'health']
        if health_needs and health_needs[0].level > 70:
            print(f"{sim.name} focuses on their health needs.")
            health_needs[0].level -= 25
        else:
            print(f"{sim.name} feels healthy and decides to engage in other activities.")

class SocialInteractionStrategy(DecisionStrategy):
    def decide(self, sim):
        social_events = [want for want in sim.wants if 'social' in want.description.lower()]
        if social_events:
            event = random.choice(social_events)
            print(f"{sim.name} decides to engage in social interaction: {event.description}")
            event.pursue()
        else:
            print(f"{sim.name} has no social events to attend and feels lonely.")

class CrisisManagementStrategy(DecisionStrategy):
    def decide(self, sim):
        critical_issues = [need for need in sim.needs if need.level > 90]
        if critical_issues:
            crisis = max(critical_issues, key=lambda x: x.level)
            print(f"{sim.name} is managing a crisis related to: {crisis.name}")
            crisis.level -= 30
        else:
            print(f"{sim.name} has no crises to manage and enjoys a calm day.")

class OpportunisticStrategy(DecisionStrategy):
    def decide(self, sim):
        opportunities = [want for want in sim.wants if 'opportunity' in want.description.lower()]
        urgent_needs = [need for need in sim.needs if need.level > 80]
        if opportunities and not urgent_needs:
            opportunity = random.choice(opportunities)
            print(f"{sim.name} seizes an opportunity: {opportunity.description}")
            opportunity.pursue()
        elif urgent_needs:
            need = max(urgent_needs, key=lambda x: x.level)
            print(f"{sim.name} addresses an urgent need: {need.name}")
            need.level -= 20
        else:
            print(f"{sim.name} has no opportunities or urgent needs and decides to relax.")


class DistractionStrategy(DecisionStrategy):
    def decide(self, sim):
        if random.random() < 0.3:  # 30% chance to focus on a random want instead of a need
            if sim.wants:
                want = random.choice(sim.wants)
                print(f"{sim.name} is distracted by their want: {want.description}")
                want.pursue()
        else:
            # Otherwise, address the most urgent need
            urgent_needs = sorted(sim.needs, key=lambda x: x.level, reverse=True)
            if urgent_needs[0].level > 80:
                print(f"{sim.name} is addressing their urgent need: {urgent_needs[0].name}")
                urgent_needs[0].level -= 20


class FocusBasedStrategy(DecisionStrategy):
    def decide(self, sim):
        focus_level = random.randint(1, 10)  # Random focus level
        most_urgent_need = max(sim.needs, key=lambda x: x.level)

        if focus_level > 7 and most_urgent_need.level < 90:
            print(f"{sim.name} is highly focused and ignoring their needs")
            sim.perform()  # Assumes the Sim class has a perform method that activates the current role
        else:
            urgent_needs = sorted(sim.needs, key=lambda x: x.level, reverse=True)
            if urgent_needs[0].level > 80:
                print(f"{sim.name} is addressing their urgent need: {urgent_needs[0].name}")
                urgent_needs[0].level -= 20


class OverwhelmStrategy(DecisionStrategy):
    def decide(self, sim):
        urgent_needs = [need for need in sim.needs if need.level > 80]
        if len(urgent_needs) > 2:
            print(f"{sim.name} is overwhelmed and might take no action")
            if random.random() < 0.5:
                random.choice(urgent_needs).level -= 10
        else:
            urgent_needs = sorted(sim.needs, key=lambda x: x.level, reverse=True)
            if urgent_needs[0].level > 80:
                print(f"{sim.name} is addressing their urgent need: {urgent_needs[0].name}")
                urgent_needs[0].level -= 20


class PrioritizationShiftStrategy(DisabledDecisionStrategy):
    def decide(self, sim):
        if sim.environment.weather == "Stormy":
            print(f"{sim.name} shifts focus to comfort due to stormy weather")
            comfort_need = next((need for need in sim.needs if need.name == 'rest'), None)
            if comfort_need:
                comfort_need.level -= 20
        else:
            urgent_needs = sorted(sim.needs, key=lambda x: x.level, reverse=True)
            if urgent_needs[0].level > 80:
                print(f"{sim.name} is addressing their urgent need: {urgent_needs[0].name}")
                urgent_needs[0].level -= 20


class RandomAttentionStrategy(DecisionStrategy):
    def decide(self, sim):
        attention_span = random.randint(1, 100)

        if attention_span > 80:
            urgent_needs = sorted(sim.needs, key=lambda x: x.level, reverse=True)
            if urgent_needs[0].level > 80:
                print(f"{sim.name} is addressing their urgent need: {urgent_needs[0].name}")
                urgent_needs[0].level -= 20
        elif attention_span > 40:
            urgent_needs = [need for need in sim.needs if need.level > 80]
            if urgent_needs:
                need = random.choice(urgent_needs)
                print(f"{sim.name} is urgently addressing their need: {need.name}")
                need.level -= 20
            elif sim.wants:
                want = random.choice(sim.wants)
                print(f"{sim.name} is pursuing their want: {want.description}")
                want.pursue()
        else:
            print(f"{sim.name} has a low attention span today and may ignore important needs")
            if sim.wants:
                sim.wants[0].pursue()

class StrategicPlanningStrategy(DecisionStrategy):
    def decide(self, sim):
        # Evaluate all options and choose the best long-term strategy
        options = []
        for need in sim.needs:
            if need.level > 70:
                options.append((need, need.level - 10))  # Hypothetical benefit of addressing the need

        for want in sim.wants:
            options.append((want, want.satisfaction_level + 5))  # Hypothetical benefit of pursuing the want

        if options:
            best_option = max(options, key=lambda x: x[1])  # Choose the option with the highest benefit
            if isinstance(best_option[0], Need):
                print(f"{sim.name} is strategically addressing their need: {best_option[0].name}")
                best_option[0].level -= 20
            elif isinstance(best_option[0], Want):
                print(f"{sim.name} is strategically pursuing their want: {best_option[0].description}")
                best_option[0].pursue()

class LeisureFocusedStrategy(DecisionStrategy):
    def decide(self, sim):
        leisure_activities = [want for want in sim.wants if 'leisure' in want.description.lower()]
        if leisure_activities:
            activity = random.choice(leisure_activities)
            print(f"{sim.name} chooses to relax with leisure activity: {activity.description}")
            activity.pursue()
        else:
            print(f"{sim.name} has no leisure activities, feeling restless.")

class CrisisAvoidanceStrategy(DecisionStrategy):
    def decide(self, sim):
        if any(need.level > 85 for need in sim.needs):
            crisis_need = max(sim.needs, key=lambda x: x.level)
            print(f"{sim.name} avoids crisis by addressing: {crisis_need.name}")
            crisis_need.level -= 15
        else:
            print(f"{sim.name} has no immediate crises, feeling at ease.")

class HealthAndWellnessStrategy(DecisionStrategy):
    def decide(self, sim):
        health_related_needs = [need for need in sim.needs if need.name in ['health', 'rest']]
        if health_related_needs:
            need_to_address = min(health_related_needs, key=lambda x: x.level)
            print(f"{sim.name} focuses on their health and wellness by addressing: {need_to_address.name}")
            need_to_address.level -= 20
        else:
            print(f"{sim.name} is in good health and relaxes.")

class AdaptiveResponseStrategy(DecisionStrategy):
    def decide(self, sim):
        # Sim adapts based on the most pressing needs or the best opportunities
        if sim.needs and sim.wants:
            most_pressing_need = min(sim.needs, key=lambda x: x.level)
            most_desirable_want = max(sim.wants, key=lambda x: x.satisfaction_level)
            if most_pressing_need.level < 50 and most_desirable_want.satisfaction_level > 50:
                print(f"{sim.name} adapts by prioritizing want: {most_desirable_want.description}")
                most_desirable_want.pursue()
            else:
                print(f"{sim.name} adapts by addressing need: {most_pressing_need.name}")
                most_pressing_need.level -= 20
        else:
            print(f"{sim.name} finds themselves in a balanced state with nothing urgent to address.")

class EnvironmentalAwarenessStrategy(DecisionStrategy):
    def decide(self, sim):
        # Decision making based on environmental cues
        if sim.environment.weather == "Rainy":
            print(f"{sim.name} decides to stay indoors due to rain.")
            indoor_activity = next((want for want in sim.wants if 'indoor' in want.description.lower()), None)
            if indoor_activity:
                indoor_activity.pursue()
        else:
            print(f"{sim.name} enjoys the outdoors on a sunny day.")
            outdoor_activity = next((want for want in sim.wants if 'outdoor' in want.description.lower()), None)
            if outdoor_activity:
                outdoor_activity.pursue()

class ProactiveHealthManagementStrategy(DecisionStrategy):
    def decide(self, sim):
        # Proactively manage health needs before they become critical
        health_need = next((need for need in sim.needs if need.name == 'health'), None)
        if health_need and health_need.level > 50:
            print(f"{sim.name} proactively manages their health.")
            health_need.level -= 30
        else:
            print(f"{sim.name} feels healthy today and skips the health routine.")

class SocialButterflyStrategy(DecisionStrategy):
    def decide(self, sim):
        # Prioritize social interactions above all else
        social_events = [want for want in sim.wants if 'meet' in want.description.lower()]
        if social_events:
            event = random.choice(social_events)
            print(f"{sim.name} decides to socialize at: {event.description}")
            event.pursue()
        else:
            print(f"{sim.name} has no social events today and feels isolated.")


class TaskCompletionStrategy(DisabledDecisionStrategy):
    def decide(self, sim):
        # Focus on completing tasks irrespective of need levels
        if sim.tasks:
            task = sim.tasks.pop(0)  # Assuming tasks are sorted by some priority
            print(f"{sim.name} is completing the task: {task.description}")
            task.complete()  # Assuming tasks have a complete method
        else:
            print(f"{sim.name} has no tasks today and takes a break.")

class RiskTakingStrategy(DecisionStrategy):
    def decide(self, sim):
        # Take risks by engaging in high-reward activities
        risky_wants = [want for want in sim.wants if 'risk' in want.description.lower()]
        if risky_wants:
            risk = random.choice(risky_wants)
            print(f"{sim.name} decides to take a risk with: {risk.description}")
            risk.pursue()
        else:
            print(f"{sim.name} finds no risky opportunities today and chooses safety.")



