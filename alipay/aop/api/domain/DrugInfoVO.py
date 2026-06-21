#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DrugInfoVO(AlipayModel):
    drug_cnt: Optional[str] = None
    drug_spec: Optional[str] = None
    drug_unit: Optional[str] = None
    generic_name: Optional[str] = None
    usage_dosage: Optional[str] = None
