#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlcoholHistory import AlcoholHistory
from alipay.aop.api.domain.AllergyHistory import AllergyHistory
from alipay.aop.api.domain.DiseaseHistory import DiseaseHistory
from alipay.aop.api.domain.FamilyHistory import FamilyHistory
from alipay.aop.api.domain.MedicineHistory import MedicineHistory
from alipay.aop.api.domain.PregnancyHistory import PregnancyHistory
from alipay.aop.api.domain.SmokingHistory import SmokingHistory
from alipay.aop.api.domain.SurgicalHistory import SurgicalHistory
from alipay.aop.api.domain.VaccinationHistory import VaccinationHistory
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HealthHistory(AlipayModel):
    alcohol_history: Optional[AlcoholHistory] = None
    allergy_history_list: Optional[List[AllergyHistory]] = None
    disease_history_list: Optional[List[DiseaseHistory]] = None
    family_history_list: Optional[List[FamilyHistory]] = None
    medicine_history_list: Optional[List[MedicineHistory]] = None
    pregnancy_history: Optional[PregnancyHistory] = None
    smoking_history: Optional[SmokingHistory] = None
    surgical_history_list: Optional[List[SurgicalHistory]] = None
    vaccination_history_list: Optional[List[VaccinationHistory]] = None
