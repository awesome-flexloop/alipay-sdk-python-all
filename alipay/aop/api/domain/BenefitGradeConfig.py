#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitGradeConfig(AlipayModel):
    background_url: Optional[str] = None
    detail: Optional[str] = None
    grade: Optional[str] = None
    page_url: Optional[str] = None
    point: Optional[str] = None
    point_discount: Optional[str] = None
