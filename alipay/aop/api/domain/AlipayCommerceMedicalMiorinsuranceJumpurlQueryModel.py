#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMiorinsuranceJumpurlQueryModel(AlipayModel):
    insurance_code: Optional[str] = None
    mi_code: Optional[str] = None
    source: Optional[str] = None
