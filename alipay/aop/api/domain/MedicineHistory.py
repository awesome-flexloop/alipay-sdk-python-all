#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicineFrequency import MedicineFrequency
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicineHistory(AlipayModel):
    medication_end_date: Optional[str] = None
    medication_start_date: Optional[str] = None
    medicine_frequency: Optional[MedicineFrequency] = None
    medicine_name: Optional[str] = None
