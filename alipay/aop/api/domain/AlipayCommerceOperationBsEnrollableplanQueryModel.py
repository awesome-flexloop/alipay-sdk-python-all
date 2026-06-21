#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceOperationBsEnrollableplanQueryModel(AlipayModel):
    channel: Optional[str] = None
    merchant_benefit_types: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    plan_name: Optional[str] = None
    solution_code: Optional[str] = None
