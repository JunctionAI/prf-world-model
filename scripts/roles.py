import re


def role_weight(r):
    rl = r.lower()
    if 'deputy chair' in rl or 'deputy chairman' in rl or 'vice president' in rl: return 2.0, 'deputy_chair'
    if re.search(r'\bchair|chairman|chairperson|president\b', rl) and 'chief' not in rl: return 3.0, 'chair'
    if 'chief executive' in rl or rl.startswith('ceo') or 'co-founder' in rl or 'founder' in rl or rl=='managing director' or 'owner' in rl or 'executive director' == rl.strip(): return 2.5, 'ceo'
    if 'director' in rl or 'member' in rl or 'trustee' in rl or 'councillor' in rl or 'committee' in rl or 'partner' in rl or 'council' in rl or 'appointee' in rl: return 1.5, 'director'
    return 1.0, 'executive'
