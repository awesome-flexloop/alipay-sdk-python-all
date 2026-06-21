#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcCreditIsvcapitalFreezeModel(AlipayModel):
    enterprise_code: Optional[str] = None
    enterprise_id: Optional[str] = None
    freeze_amount: Optional[str] = None
    out_freeze_no: Optional[str] = None
