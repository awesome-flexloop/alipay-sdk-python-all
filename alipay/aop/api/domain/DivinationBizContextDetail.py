#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DivinationBizContextDetail(AlipayModel):
    category: Optional[str] = None
    conclusion: Optional[str] = None
    divination_id: Optional[str] = None
    grade: Optional[str] = None
    insight: Optional[str] = None
    interpretation: Optional[str] = None
    name: Optional[str] = None
    poem: Optional[str] = None
    reference: Optional[str] = None
    sequence_number: Optional[str] = None
