#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.PriceInformation import PriceInformation
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PaymentInformation(AlipayModel):
    action: Optional[str] = None
    amount: Optional[PriceInformation] = None
    request_no: Optional[str] = None
