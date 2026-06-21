#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcCreditIsvwithdrawQueryModel(AlipayModel):
    alipay_pay_no: Optional[str] = None
    enterprise_id: Optional[str] = None
