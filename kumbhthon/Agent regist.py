print("\n********* Kumbh Mela – Agent Management 2025 *********\n")


class Agent:
    def __init__(self, agent_id, name, mobile_no, location, commission_rate):
        self.agent_id = agent_id
        self.name = name
        self.mobile_no = mobile_no
        self.location = location
        self.commission_rate = commission_rate

    def display(self):
        print(f"{self.agent_id}  |  {self.name}  |  {self.mobile_no}  |  {self.location}  |  {self.commission_rate}%")



class AgentSystem:
    def __init__(self):
        self.agents = self.default_agents()

    def default_agents(self):
        """Creates 5 default agents."""
        return [
            Agent("A001", "Ramesh Patil", "9876543210", "Trimbak Road", 10),
            Agent("A002", "Suresh Yadav", "9123456780", "Panchvati", 12),
            Agent("A003", "Meena Joshi", "9801234567", "Ramkund", 8),
            Agent("A004", "Deepak Sharma", "9090909090", "Mumbai Naka", 15),
            Agent("A005", "Priya Deshmukh", "9812345678", "CBS Bus Stand", 9)
        ]

    def generate_agent_id(self):
        """Generate new ID for new agents."""
        last_id = self.agents[-1].agent_id
        num = int(last_id[1:]) + 1
        return f"A{num:03d}"

    def show_all_agents(self):
        print("\n========== AVAILABLE AGENTS ==========")
        print("ID     | Name            | Mobile       | Location       | Commission")
        print("-----------------------------------------------------------------------")
        for agent in self.agents:
            agent.display()
        print("-----------------------------------------------------------------------")

    def register_new_agent(self):
        """Registers a new agent."""
        print("\n----- Register New Agent -----")

        new_id = self.generate_agent_id()
        print("Generated Agent ID:", new_id)

        name = input("Enter Agent Name: ")
        mobile = input("Enter Mobile Number: ")
        location = input("Enter Location: ")
        commission = float(input("Enter Commission Rate (%): "))

        new_agent = Agent(new_id, name, mobile, location, commission)
        self.agents.append(new_agent)

        print("\nNew agent added successfully!")
        new_agent.display()

    def choose_agent(self):
        """Select agent by entering ID."""
        self.show_all_agents()

        agent_id = input("\nEnter Agent ID to select (e.g., A001): ").strip().upper()

        for agent in self.agents:
            if agent.agent_id == agent_id:
                print("\nYou selected:")
                agent.display()
                return agent   

        print("\nInvalid Agent ID! Please try again.")
        return None

    def run(self):
        while True:
            print("\n********* Agent Module – Kumbh Mela 2025 *********")
            print("1. Show Agent List")
            print("2. Select an Agent")
            print("3. Register New Agent")
            print("4. Exit")
            choice = input("Enter your choice (1/2/3/4): ")

            if choice == "1":
                self.show_all_agents()
            elif choice == "2":
                selected = self.choose_agent()
                if selected:
                    print("\nAgent Selected Successfully!")
            elif choice == "3":
                self.register_new_agent()
            elif choice == "4":
                print("Exiting Agent Module...")
                break
            else:
                print("Invalid choice! Try again.\n")


if __name__ == "__main__":
    system = AgentSystem()
    system.run()
