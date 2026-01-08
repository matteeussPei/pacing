import os
import sys

# Garantir import dos módulos do projeto ao executar a partir de scripts/
ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from alerts import AlertSystem

sample_campaign = {
    'campaign_name': 'Campanha Teste',
    'platform': 'Meta',
    'cpa': 100.0,
    'roas': 1.2,
    'status': 'under_pacing',
    'pacing_ratio': 0.6,
    'spend': 500.0,
}

if __name__ == '__main__':
    alert_system = AlertSystem()
    alert_system.evaluate_campaign(sample_campaign)
    alert_system.check_global_limits(9500.0)
    alert_system.notify()
