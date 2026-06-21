#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalInsuredCityList import MedicalInsuredCityList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalCardInfoList(AlipayModel):
    family_medical_card_id: Optional[str] = None
    family_user_id: Optional[str] = None
    insured_cities: Optional[MedicalInsuredCityList] = None
    insured_status: Optional[str] = None
    medical_card_id: Optional[str] = None
    status: Optional[str] = None
