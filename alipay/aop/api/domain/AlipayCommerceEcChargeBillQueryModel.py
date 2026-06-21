#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcChargeBillQueryModel(AlipayModel):
    bill_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    pay_no: Optional[str] = None
