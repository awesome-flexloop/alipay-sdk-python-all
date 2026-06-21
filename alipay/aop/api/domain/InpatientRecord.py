#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.SurgeryInfo import SurgeryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InpatientRecord(AlipayModel):
    data_id: Optional[str] = None
    days: Optional[str] = None
    department_name: Optional[str] = None
    discharge_date: Optional[str] = None
    hospital_name: Optional[str] = None
    in_date: Optional[str] = None
    recovery_date: Optional[str] = None
    recovery_department_name: Optional[str] = None
    recovery_memo: Optional[str] = None
    surgery_info: Optional[SurgeryInfo] = None
    traditional_chinese_medicine_diagnosis: Optional[str] = None
    way: Optional[str] = None
    western_medicine_diagnosis: Optional[str] = None
