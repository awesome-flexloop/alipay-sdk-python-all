#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.WesternMedicationInformation import WesternMedicationInformation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class WesternMedicine(AlipayModel):
    medication_information_list: Optional[List[WesternMedicationInformation]] = None
