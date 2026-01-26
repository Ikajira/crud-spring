"""
Classe principal para análise de dados
"""
import pandas as pd
import numpy as np
from typing import Dict, List, Optional, Tuple
import logging

logger = logging.getLogger(__name__)

class DataAnalyzer:
    """Analisador de dados principal"""
    
    def __init__(self):
        self.data: Optional[pd.DataFrame] = None
        self.numeric_columns: List[str] = []
        self.categorical_columns: List[str] = []
        self.datetime_columns: List[str] = []
        
    def load_data(self, uploaded_file) -> bool:
        """Carregar dados de arquivo enviado"""
        try:
            file_extension = uploaded_file.name.split('.')[-1].lower()
            
            if file_extension == 'csv':
                self.data = pd.read_csv(uploaded_file)
            elif file_extension in ['xlsx', 'xls']:
                self.data = pd.read_excel(uploaded_file)
            elif file_extension == 'json':
                self.data = pd.read_json(uploaded_file)
            else:
                logger.error(f"Formato não suportado: {file_extension}")
                return False
            
            self._process_columns()
            logger.info(f"Dados carregados. Shape: {self.data.shape}")
            return True
            
        except Exception as e:
            logger.error(f"Erro ao carregar dados: {e}")
            return False
    
    def _process_columns(self):
        """Processar e classificar colunas"""
        # Colunas numéricas
        self.numeric_columns = self.data.select_dtypes(
            include=[np.number]
        ).columns.tolist()
        
        # Colunas categóricas
        self.categorical_columns = self.data.select_dtypes(
            include=['object', 'category']
        ).columns.tolist()
        
        # Tentar identificar colunas de data
        for col in self.data.columns:
            if pd.api.types.is_datetime64_any_dtype(self.data[col]):
                self.datetime_columns.append(col)
            elif self.data[col].dtype == 'object':
                try:
                    pd.to_datetime(self.data[col])
                    self.datetime_columns.append(col)
                except:
                    pass
    
    def get_summary(self) -> Dict:
        """Obter resumo estatístico"""
        if self.data is None:
            return {}
        
        summary = {
            'shape': self.data.shape,
            'missing_values': self.data.isnull().sum().to_dict(),
            'dtypes': self.data.dtypes.to_dict(),
            'numeric_summary': self.data[self.numeric_columns].describe() 
                if self.numeric_columns else None,
            'categorical_summary': self.data[self.categorical_columns].describe(include='all') 
                if self.categorical_columns else None
        }
        
        return summary
    
    def clean_data(self) -> Dict[str, int]:
        """Limpar dados e retornar estatísticas"""
        stats = {
            'initial_rows': len(self.data),
            'duplicates_removed': 0,
            'nulls_filled': 0
        }
        
        # Remover duplicatas
        initial_rows = len(self.data)
        self.data = self.data.drop_duplicates()
        stats['duplicates_removed'] = initial_rows - len(self.data)
        
        # Preencher valores nulos
        for col in self.numeric_columns:
            null_count = self.data[col].isnull().sum()
            if null_count > 0:
                self.data[col] = self.data[col].fillna(self.data[col].median())
                stats['nulls_filled'] += null_count
        
        for col in self.categorical_columns:
            null_count = self.data[col].isnull().sum()
            if null_count > 0:
                mode_val = self.data[col].mode()
                fill_value = mode_val[0] if not mode_val.empty else 'Unknown'
                self.data[col] = self.data[col].fillna(fill_value)
                stats['nulls_filled'] += null_count
        
        return stats
    
    def get_correlation_matrix(self) -> pd.DataFrame:
        """Obter matriz de correlação"""
        if len(self.numeric_columns) < 2:
            return pd.DataFrame()
        
        return self.data[self.numeric_columns].corr()