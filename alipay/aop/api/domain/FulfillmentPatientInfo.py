#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FulfillmentPatientInfo(AlipayModel):
    age: Optional[str] = None
    disease_desc: Optional[str] = None
    gender: Optional[str] = None
    id_card_no: Optional[str] = None
    id_card_type: Optional[str] = None
    mindful_male_flag: Optional[str] = None
    patient_name: Optional[str] = None
    patient_relation: Optional[str] = None
    phone: Optional[str] = None
