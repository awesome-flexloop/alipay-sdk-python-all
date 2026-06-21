#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PatientInfo(AlipayModel):
    allergy_history: Optional[str] = None
    family_medical_history: Optional[str] = None
    kidney_function: Optional[str] = None
    lactation_status: Optional[str] = None
    liver_function: Optional[str] = None
    medical_history: Optional[str] = None
    past_history: Optional[str] = None
    patient_age: Optional[str] = None
    patient_age_unit: Optional[str] = None
    patient_birthday: Optional[str] = None
    patient_gender: Optional[str] = None
    patient_id: Optional[str] = None
    patient_name: Optional[str] = None
    pregnancy_status: Optional[str] = None
    preparation_status: Optional[str] = None
    weight: Optional[str] = None
