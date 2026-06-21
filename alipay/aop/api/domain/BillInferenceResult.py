#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BillInferenceResult(AlipayModel):
    angle: Optional[str] = None
    bill_score: Optional[str] = None
    bill_version: Optional[str] = None
    capital_sum: Optional[str] = None
    date: Optional[str] = None
    name: Optional[str] = None
    no: Optional[str] = None
    rotate_shape: Optional[str] = None
    title: Optional[str] = None
