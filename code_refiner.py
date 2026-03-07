def refine_code(code, language):
    explanation = []
    refined = code

    # Python fixes
    if language == "Python":
        lines = refined.split("\n")
        new_lines = []
        for line in lines:
            if "for" in line and ":" not in line:
                line = line + ":"
                explanation.append("Added missing colon in loop")
            if "if" in line and ":" not in line:
                line = line + ":"
                explanation.append("Added missing colon in if statement")
            new_lines.append(line)
        refined = "\n".join(new_lines)
        if refined.count("(") > refined.count(")"):
            refined += ")"
            explanation.append("Added missing closing bracket")

    # C / C++ fixes
    if language in ["C","C++"]:
        lines = refined.split("\n")
        new_lines = []
        for line in lines:
            if ("printf" in line or "cout" in line) and ";" not in line:
                line += ";"
                explanation.append("Added missing semicolon")
            new_lines.append(line)
        refined = "\n".join(new_lines)

    # Java fixes
    if language == "Java":
        if "System.out.println" in refined and ";" not in refined:
            refined += ";"
            explanation.append("Added missing semicolon")

    if not explanation:
        explanation.append("No major errors detected")

    return refined, explanation

# Simple score: based on presence of errors (max 10)
def estimate_score(code):
    errors = 0
    if ";" not in code:
        errors += 2
    if "(" not in code or ")" not in code:
        errors += 2
    if "{" in code and "}" not in code:
        errors += 2
    if ":" in code and code.count(":") < 1:
        errors += 1
    score = max(10 - errors, 0)
    return score

# Simple time complexity estimator
def estimate_complexity(code):
    if "for" in code and "for" in code.split("\n")[-1]:
        return "O(n²) (nested loops detected)"
    elif "for" in code:
        return "O(n) (single loop)"
    else:
        return "O(1)"