#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UserIdentity import UserIdentity
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessPaymenthubQueryModel(AlipayModel):
    instruction_id: Optional[str] = None
    instruction_type: Optional[str] = None
    merchant_order_no: Optional[str] = None
    out_request_no: Optional[str] = None
    pay_request_no: Optional[str] = None
    payer: Optional[UserIdentity] = None
