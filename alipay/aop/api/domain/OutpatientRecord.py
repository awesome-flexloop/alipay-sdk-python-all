#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OutpatientRecord(AlipayModel):
    complaint: Optional[str] = None
    data_id: Optional[str] = None
    date: Optional[str] = None
    department_name: Optional[str] = None
    hospital_name: Optional[str] = None
    illness_history: Optional[str] = None
    physical_exam: Optional[str] = None
    result: Optional[str] = None
    treatment_advice: Optional[str] = None
    type: Optional[str] = None
