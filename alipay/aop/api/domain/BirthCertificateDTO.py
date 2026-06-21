#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BirthCertificateDTO(AlipayModel):
    birth_gestational_weeks: Optional[str] = None
    birth_length: Optional[str] = None
    birth_medical_institution: Optional[str] = None
    birth_time: Optional[str] = None
    birth_weight: Optional[str] = None
    date_issue: Optional[str] = None
    father_address: Optional[str] = None
    father_age: Optional[str] = None
    father_country: Optional[str] = None
    father_id_card: Optional[str] = None
    father_name: Optional[str] = None
    father_nationality: Optional[str] = None
    full_name: Optional[str] = None
    mother_address: Optional[str] = None
    mother_age: Optional[str] = None
    mother_country: Optional[str] = None
    mother_id_card: Optional[str] = None
    mother_name: Optional[str] = None
    mother_nationality: Optional[str] = None
    number: Optional[str] = None
    place_birth: Optional[str] = None
    sex: Optional[str] = None
