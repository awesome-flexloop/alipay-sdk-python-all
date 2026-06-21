#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BankOrderInfo(AlipayModel):
    bank_serial_no: Optional[str] = None
    capital_serial_no: Optional[str] = None
