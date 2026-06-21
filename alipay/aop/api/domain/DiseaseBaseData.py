#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiseaseBaseData(AlipayModel):
    clinical_symptoms: Optional[str] = None
    common_disease: Optional[str] = None
    complication: Optional[str] = None
    department_info: Optional[str] = None
    disease_alias: Optional[str] = None
    disease_cycle: Optional[str] = None
    disease_introduction: Optional[str] = None
    disease_name_cn: Optional[str] = None
    disease_name_en: Optional[str] = None
    disease_position: Optional[str] = None
    disease_symptom: Optional[str] = None
    genetic: Optional[str] = None
    infectivity: Optional[str] = None
    multiple_population: Optional[str] = None
