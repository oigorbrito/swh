"""Expected random fixed-policy mixture; not a live benchmark."""
def mixture(low_cost, low_quality, high_cost, high_quality, cost, quality):
    if not low_cost <= cost <= high_cost or high_cost <= low_cost:
        raise ValueError("cost outside nondegenerate interpolation range")
    alpha = (cost-low_cost)/(high_cost-low_cost)
    expected = low_quality+alpha*(high_quality-low_quality)
    return alpha, expected, 100*(quality-expected)

CASES = [
    ("DeepSWE Astra/Luna", .036,212/339,1,245/339,
     [("Plan/Execute",.179,235/339),("Composite",.713,245/339),("Stage",.774,247/339)]),
    ("DeepSWE open",11,228/339,110,259/339,
     [("Composite",75,252/339),("Stage",88,82/113)]),
    ("SWE-Atlas",.016,131/372,1,223/372,
     [("Plan/Execute",.262,177/372),("Composite replay",.886,217/372),("Stage",.908,218/372)]),
    ("TB2.1",71.31,.7416,148.83,.7715,
     [("classifier",109.04,.794),("Stage",109.81,.7903),("Escalation",122.63,.798),("Jev replay",92.12,.8202)])
]
if __name__ == "__main__":
    for name,cl,pl,ch,ph,arms in CASES:
        for policy,c,p in arms:
            print(name,policy,*mixture(cl,pl,ch,ph,c,p))
