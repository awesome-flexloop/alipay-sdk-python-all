#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DrugItemInfo import DrugItemInfo
from alipay.aop.api.domain.HealthSymptom import HealthSymptom
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiagnosisDisease(AlipayModel):
    drug_item_infos: Optional[List[DrugItemInfo]] = None
    icd_code: Optional[str] = None
    icd_name: Optional[str] = None
    symptoms: Optional[List[HealthSymptom]] = None
