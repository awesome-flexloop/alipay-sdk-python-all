#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InterTradeBillConsultOpenApiResult(AlipayModel):
    create_opposite_bill: Optional[str] = None
    inter_trade: Optional[str] = None
    opposite_ou_code: Optional[str] = None
    relation_type: Optional[str] = None
    self_ou_code: Optional[str] = None
