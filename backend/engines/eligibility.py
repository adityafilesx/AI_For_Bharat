"""Eligibility Rule Engine for Sahayak AI
Evaluates beneficiary profiles against structured scheme eligibility rules."""

import json
import os
from typing import List, Dict, Any, Optional


def load_schemes() -> List[Dict]:
    """Load scheme database from JSON file."""
    schemes_path = os.path.join(os.path.dirname(__file__), '..', 'database', 'schemes.json')
    with open(schemes_path, 'r', encoding='utf-8') as f:
        return json.load(f)


OPERATORS = {
    'eq': lambda a, b: a == b,
    'neq': lambda a, b: a != b,
    'lte': lambda a, b: a <= b,
    'gte': lambda a, b: a >= b,
    'lt': lambda a, b: a < b,
    'gt': lambda a, b: a > b,
    'in': lambda a, b: a in b,
    'not_in': lambda a, b: a not in b,
    'contains': lambda a, b: b in a if isinstance(a, (list, str)) else False,
    'between': lambda a, b: b[0] <= a <= b[1] if isinstance(b, list) and len(b) == 2 else False,
}


def evaluate_rule(profile: Dict, rule: Dict) -> Dict:
    """Evaluate a single rule against a profile.
    
    Returns:
        dict with keys: passed, field, operator, expected, actual, label
    """
    field = rule.get('field', '')
    operator = rule.get('operator', 'eq')
    expected = rule.get('value')
    label = rule.get('label', f'{field} {operator} {expected}')
    
    actual = profile.get(field)
    
    if actual is None:
        return {
            'passed': False,
            'field': field,
            'operator': operator,
            'expected': expected,
            'actual': None,
            'label': label,
            'reason': f'Field "{field}" not found in profile'
        }
    
    op_func = OPERATORS.get(operator)
    if not op_func:
        return {
            'passed': False,
            'field': field,
            'operator': operator,
            'expected': expected,
            'actual': actual,
            'label': label,
            'reason': f'Unknown operator: {operator}'
        }
    
    try:
        passed = op_func(actual, expected)
    except (TypeError, ValueError) as e:
        passed = False
    
    return {
        'passed': passed,
        'field': field,
        'operator': operator,
        'expected': expected,
        'actual': actual,
        'label': label,
        'reason': '' if passed else f'{label} — your value: {actual}'
    }


def check_eligibility(profile: Dict, scheme: Dict) -> Dict:
    """Check a single profile against a single scheme.
    
    Returns:
        dict with: scheme_id, scheme_name, eligible, benefit, matched_rules, failed_rules, confidence
    """
    rules = scheme.get('eligibility_rules', [])
    matched = []
    failed = []
    
    for rule in rules:
        result = evaluate_rule(profile, rule)
        if result['passed']:
            matched.append(result)
        else:
            failed.append(result)
    
    total_rules = len(rules)
    matched_count = len(matched)
    
    eligible = len(failed) == 0 and total_rules > 0
    confidence = (matched_count / total_rules * 100) if total_rules > 0 else 0
    
    return {
        'scheme_id': scheme['scheme_id'],
        'scheme_name': scheme['name'],
        'scheme_name_hi': scheme.get('name_hi', ''),
        'category': scheme.get('category', ''),
        'ministry': scheme.get('ministry', ''),
        'eligible': eligible,
        'benefit': scheme.get('benefit', ''),
        'benefit_amount': scheme.get('benefit_amount', 0),
        'matched_rules': matched,
        'failed_rules': failed,
        'confidence': round(confidence, 1),
        'total_rules': total_rules,
        'required_documents': scheme.get('required_documents', []),
        'application_url': scheme.get('application_url', ''),
        'csc_processable': scheme.get('csc_processable', False)
    }


def check_all_schemes(profile: Dict, scheme_ids: Optional[List[str]] = None) -> List[Dict]:
    """Check a profile against all (or specified) schemes.
    
    Returns list of eligibility results sorted by confidence (eligible first).
    """
    schemes = load_schemes()
    
    if scheme_ids:
        schemes = [s for s in schemes if s['scheme_id'] in scheme_ids]
    
    results = []
    for scheme in schemes:
        result = check_eligibility(profile, scheme)
        results.append(result)
    
    # Sort: eligible first, then by confidence descending
    results.sort(key=lambda x: (-int(x['eligible']), -x['confidence']))
    
    return results


def batch_check(profiles: List[Dict], scheme_ids: Optional[List[str]] = None) -> List[Dict]:
    """Batch eligibility check for multiple profiles.
    
    Returns list of {profile_name, profile_id, results: [eligibility_results]}
    """
    batch_results = []
    for profile in profiles:
        results = check_all_schemes(profile, scheme_ids)
        eligible_count = sum(1 for r in results if r['eligible'])
        batch_results.append({
            'profile_name': profile.get('name', 'Unknown'),
            'profile_id': profile.get('id', ''),
            'total_schemes_checked': len(results),
            'eligible_count': eligible_count,
            'results': results
        })
    return batch_results
