#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcBalancePeriodModifyModel(AlipayModel):
    account_id: Optional[str] = None
    agreement_no: Optional[str] = None
    bill_day: Optional[str] = None
    enterprise_id: Optional[str] = None
