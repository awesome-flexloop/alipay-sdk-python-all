#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MedicationInformation import MedicationInformation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TraditionalChineseMedicine(AlipayModel):
    medication_information_list: Optional[List[MedicationInformation]] = None
    usage: Optional[str] = None
