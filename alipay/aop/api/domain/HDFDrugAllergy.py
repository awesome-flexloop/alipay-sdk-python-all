#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class HDFDrugAllergy(AlipayModel):
    allergy_desc: Optional[str] = None
    is_allergy: Optional[str] = None
