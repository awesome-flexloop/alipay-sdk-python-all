#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicationGuidanceItem(AlipayModel):
    cautions_desc: Optional[str] = None
    drug_name: Optional[str] = None
    drug_specifications: Optional[str] = None
