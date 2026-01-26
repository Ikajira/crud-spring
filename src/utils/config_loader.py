"""
Carregador de configurações
"""
import yaml
import os
from typing import Dict, Any

def load_config(config_path: str = "config/settings.yaml") -> Dict[str, Any]:
    """Carregar configurações do arquivo YAML"""
    default_config = {
        'app': {
            'name': 'DataDash Analytics Platform',
            'version': '1.0.0',
            'debug': False
        },
        'dashboard': {
            'theme': 'light',
            'primary_color': '#3B82F6',
            'chart_height': 500
        },
        'data': {
            'max_upload_size_mb': 100,
            'supported_formats': ['.csv', '.xlsx', '.json']
        }
    }
    
    try:
        if os.path.exists(config_path):
            with open(config_path, 'r') as file:
                config = yaml.safe_load(file)
                # Mesclar com configurações padrão
                return _merge_dicts(default_config, config)
    except Exception as e:
        print(f"Erro ao carregar configurações: {e}")
    
    return default_config

def _merge_dicts(base: Dict, custom: Dict) -> Dict:
    """Mesclar dicionários recursivamente"""
    for key, value in custom.items():
        if key in base and isinstance(base[key], dict) and isinstance(value, dict):
            _merge_dicts(base[key], value)
        else:
            base[key] = value
    return base