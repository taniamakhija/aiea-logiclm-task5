from pyswip import Prolog

prolog = Prolog()
prolog.consult("family.pl")

def translate_to_logic(question):
    if "grandparent" in question and "bart" in question:
        return "grandparent(X, bart)"
    elif "children of homer" in question:
        return "parent(homer, X)"
    elif "parents of bart" in question:
        return "parent(X, bart)"
    else:
        return None

question = input("Ask a question: ")

query = translate_to_logic(question)

if query is None:
    print("Could not understand the question.")
else:
    print("Translated to:", query)
    results = list(prolog.query(query))

    if results:
        for r in results:
            print(r["X"])
    else:
        print("No results found.")
