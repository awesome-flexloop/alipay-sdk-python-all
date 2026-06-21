#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRetailBenefitwhiteSetModel(AlipayModel):
    activity_id: Optional[str] = None
    activity_type: Optional[str] = None
    operator: Optional[str] = None
    verify_tester_list: Optional[str] = None
