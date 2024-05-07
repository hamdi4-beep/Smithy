import random
from abc import ABC, abstractmethod

class RoleStrategy(ABC):
    @abstractmethod
    def decide_role(self, sim):
        pass

class DisabledRoleStrategy(ABC):
    """
    For non-functional strategies we
    want to disable
    """


class PrimaryRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Always select the primary role (first in the list)
        if sim.roles:
            sim.active_role = sim.roles[0]
            print(f"{sim.name} is performing their primary role: {sim.active_role.title}")
class HighestPriorityRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        if sim.roles:
            # Assume roles are sorted by priority
            sim.active_role = sim.roles[0]
            print(f"{sim.name} is now performing their highest priority role: {sim.active_role.title}")

class RandomRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        if sim.roles:
            import random
            sim.active_role = random.choice(sim.roles)
            print(f"{sim.name} is now randomly performing the role: {sim.active_role.title}")


class DemandBasedRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Select a role based on external demands or conditions
        high_demand_roles = [role for role in sim.roles if role.title in ['Doctor', 'Firefighter']]
        if high_demand_roles:
            sim.active_role = random.choice(high_demand_roles)
            print(f"{sim.name} is performing a high-demand role: {sim.active_role.title}")
        elif sim.roles:
            sim.active_role = sim.roles[0]
            print(f"{sim.name} defaults to their primary role: {sim.active_role.title}")

class SkillBasedRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Select a role based on the highest skill level
        if sim.roles:
            sim.active_role = max(sim.roles, key=lambda role: sim.skills.get(role.title, 0))
            print(f"{sim.name} is performing their most skilled role: {sim.active_role.title}")

class RotationRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Rotate roles cyclically
        if sim.roles:
            sim.roles.append(sim.roles.pop(0))  # Move the first role to the end
            sim.active_role = sim.roles[0]
            print(f"{sim.name} rotates to the next role: {sim.active_role.title}")

class SpecializationRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Prioritize roles based on a specific specialization or interest
        specialized_roles = [role for role in sim.roles if 'Specialist' in role.title]
        if specialized_roles:
            sim.active_role = random.choice(specialized_roles)
            print(f"{sim.name} is performing a specialized role: {sim.active_role.title}")
        else:
            print(f"{sim.name} has no specialization and performs a general role.")

class SeasonalRoleStrategy(DisabledRoleStrategy):
    def decide_role(self, sim):
        # Select a role based on the current season
        seasonal_roles = {
            'Spring': 'Gardener',
            'Summer': 'Lifeguard',
            'Autumn': 'Teacher',
            'Winter': 'Ski Instructor'
        }
        current_season = sim.environment.season
        selected_role = next((role for role in sim.roles if role.title == seasonal_roles[current_season]), None)
        if selected_role:
            sim.active_role = selected_role
            print(f"{sim.name} is performing a seasonal role: {sim.active_role.title}")
        else:
            print(f"{sim.name} performs a non-seasonal role due to lack of seasonal options.")

class EmergencyResponseRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Activate an emergency role in response to environmental crises
        emergency_roles = ['Firefighter', 'Emergency Medical Technician']
        current_condition = sim.environment.condition
        if 'emergency' in current_condition:
            emergency_role = next((role for role in sim.roles if role.title in emergency_roles), None)
            if emergency_role:
                sim.active_role = emergency_role
                print(f"{sim.name} is responding to an emergency as a: {sim.active_role.title}")
            else:
                print(f"{sim.name} has no emergency role but stays alert.")
        else:
            print(f"{sim.name} is on standby with no current emergency.")

class LeadershipRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Select roles based on leadership potential
        leadership_roles = [role for role in sim.roles if 'Manager' in role.title or 'Lead' in role.title]
        if leadership_roles:
            sim.active_role = random.choice(leadership_roles)
            print(f"{sim.name} is performing a leadership role: {sim.active_role.title}")
        else:
            print(f"{sim.name} is not in a leadership position, performing regular duties.")

class WorkFromHomeRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Choose a role that can be performed remotely, especially under current global conditions
        remote_roles = [role for role in sim.roles if role.remote]
        if remote_roles:
            sim.active_role = random.choice(remote_roles)
            print(f"{sim.name} is working from home in the role: {sim.active_role.title}")
        else:
            print(f"{sim.name} has no remote roles available and must work onsite.")

class ExpertiseLevelRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Choose roles based on the highest expertise level
        if sim.roles:
            sim.active_role = max(sim.roles, key=lambda role: role.expertise_level)
            print(f"{sim.name} is performing their highest expertise role: {sim.active_role.title}")

class ProjectBasedRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Assign roles based on ongoing projects
        project_roles = [role for role in sim.roles if role.project_associated]
        if project_roles:
            sim.active_role = random.choice(project_roles)
            print(f"{sim.name} is working on a project-based role: {sim.active_role.title}")
        else:
            print(f"{sim.name} has no current projects and is performing routine tasks.")

class AdaptiveRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Adapt role selection based on current environmental and personal stressors
        if 'high stress' in sim.environment.context:
            stress_relieving_roles = [role for role in sim.roles if role.stress_relieving]
            if stress_relieving_roles:
                sim.active_role = random.choice(stress_relieving_roles)
                print(f"{sim.name} is performing a stress-relieving role: {sim.active_role.title}")
            else:
                print(f"{sim.name} has no stress-relieving roles and continues in a regular role.")
        else:
            sim.active_role = sim.roles[0] if sim.roles else None
            print(f"{sim.name} is performing a regular role under normal conditions.")

class WeekendRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Assign roles that are typically weekend-based
        if sim.environment.day_of_week in ['Saturday', 'Sunday']:
            weekend_roles = [role for role in sim.roles if role.is_weekend_only]
            if weekend_roles:
                sim.active_role = random.choice(weekend_roles)
                print(f"{sim.name} is performing a weekend role: {sim.active_role.title}")
            else:
                print(f"{sim.name} is relaxing or catching up on personal tasks during the weekend.")
        else:
            print(f"{sim.name} is performing weekday roles.")

class VolunteerRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Select volunteer roles based on community needs or events
        volunteer_roles = [role for role in sim.roles if role.is_volunteer]
        if volunteer_roles:
            sim.active_role = random.choice(volunteer_roles)
            print(f"{sim.name} is volunteering in the role: {sim.active_role.title}")
        else:
            print(f"{sim.name} has no volunteer roles at the moment and focuses on paid roles.")

class InternshipRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Prioritize internship roles for young or inexperienced Sims
        internship_roles = [role for role in sim.roles if 'Intern' in role.title]
        if internship_roles:
            sim.active_role = random.choice(internship_roles)
            print(f"{sim.name} is performing an internship role: {sim.active_role.title}")
        else:
            print(f"{sim.name} has no internships available and continues with regular duties.")

class SeasonalDemandRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Assign roles based on seasonal demand fluctuations
        if sim.environment.season in ['Winter', 'Summer']:
            seasonal_roles = [role for role in sim.roles if 'Seasonal' in role.title]
            if seasonal_roles:
                sim.active_role = random.choice(seasonal_roles)
                print(f"{sim.name} is responding to seasonal demand in the role: {sim.active_role.title}")
        else:
            print(f"{sim.name} is performing regular roles during off-peak seasons.")

class SeniorityRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Assign roles based on seniority and experience
        senior_roles = [role for role in sim.roles if 'Senior' in role.title]
        if senior_roles:
            sim.active_role = senior_roles[0]  # Assume the first listed is the highest seniority
            print(f"{sim.name} is performing a senior role: {sim.active_role.title}")
        else:
            print(f"{sim.name} performs less senior roles due to lack of seniority.")

class ContractBasedRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Choose roles that are currently under contract
        contract_roles = [role for role in sim.roles if role.is_under_contract]
        if contract_roles:
            sim.active_role = random.choice(contract_roles)
            print(f"{sim.name} is performing a contract-based role: {sim.active_role.title}")
        else:
            print(f"{sim.name} has no contracts currently and is looking for new opportunities.")

class RotationalDevelopmentRoleStrategy(RoleStrategy):
    def decide_role(self, sim):
        # Rotate through roles as part of a development program
        if sim.roles:
            sim.roles.append(sim.roles.pop(0))  # Move the first role to the end of the list
            sim.active_role = sim.roles[0]
            print(f"{sim.name} rotates to a new development role: {sim.active_role.title}")
        else:
            print(f"{sim.name} has no roles to rotate through and is idle.")

