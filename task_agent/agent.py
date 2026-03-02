class TaskAgent:
    def __init__(self, dry_run: bool = True, verbose: bool = False):
        self.dry_run = dry_run
        self.verbose = verbose

    def run(self, prompt: str):
        print(f"Starting agent with prompt: {prompt}")
        if self.dry_run:
            print("RUNNING IN DRY-RUN MODE. No actions will be performed.")
        else:
            print("RUNNING IN EXECUTE MODE. Humans must confirm each action.")
        
        # Skeleton for now
        print("Agent logic to be implemented...")
