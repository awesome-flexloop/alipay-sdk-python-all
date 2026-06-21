#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiseaseInfo(AlipayModel):
    disease_code_icd_10: Optional[str] = None
    disease_name: Optional[str] = None
    ext_disease_code: Optional[str] = None
