import random
import argparse

def generate_placeholder():
    words = [
        "backend", "frontend", "refactor", "hotfix", "deployment", "production", 
        "staging", "sprint", "agile", "scrum", "API", "endpoint", "cloud", 
        "serverless", "container", "kubernetes", "docker", "git", "commit", 
        "merge", "conflict", "repository", "stack", "latency", "bandwidth", 
        "database", "query", "optimization", "legacy", "technical debt", 
        "integration", "unit test", "middleware", "payload", "framework"
    ]
    
    connectors = ["on the", "via the", "to optimize", "within the", "during the", "to fix"]
    actions = ["deployed a", "pushed a", "refactored the", "monitored the", "initialized the"]

    def create_sentence():
        sentence = f"{random.choice(words).capitalize()} {random.choice(actions)} {random.choice(words)} {random.choice(connectors)} {random.choice(words)}."
        return sentence

    parser = argparse.ArgumentParser(description="Generate dev-themed lorem ipsum.")
    parser.add_argument("--paragraphs", "-p", type=int, default=1, help="Number of paragraphs")
    parser.add_argument("--sentences", "-s", type=int, default=4, help="Sentences per paragraph")
    
    args = parser.parse_args()

    output = []
    for _ in range(args.paragraphs):
        para = " ".join([create_sentence() for _ in range(args.sentences)])
        output.append(para)

    print("\n\n".join(output))

if __name__ == "__main__":
    generate_placeholder()