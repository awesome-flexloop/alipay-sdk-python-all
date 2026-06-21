#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsSumInsured(AlipayModel):
    default_value: Optional[str] = None
    max_value: Optional[str] = None
    min_value: Optional[str] = None
    sum_insured_type: Optional[str] = None
    sum_insureds: Optional[str] = None
