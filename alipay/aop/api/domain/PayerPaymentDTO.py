#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayerPaymentDTO(AlipayModel):
    account_name: Optional[str] = None
    account_no: Optional[str] = None
    inst_name: Optional[str] = None
    pay_tool_type: Optional[str] = None
