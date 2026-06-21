#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.TraditionalChineseMedicine import TraditionalChineseMedicine
from alipay.aop.api.domain.WesternMedicine import WesternMedicine
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutpatientPrescription(AlipayModel):
    data_id: Optional[str] = None
    date: Optional[str] = None
    department_name: Optional[str] = None
    hospital_name: Optional[str] = None
    result: Optional[str] = None
    traditional_chinese_medicine: Optional[TraditionalChineseMedicine] = None
    type: Optional[str] = None
    western_medicine: Optional[WesternMedicine] = None
