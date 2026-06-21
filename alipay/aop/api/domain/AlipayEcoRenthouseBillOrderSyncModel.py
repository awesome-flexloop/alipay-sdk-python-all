#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AlipayEcoRenthouseBill import AlipayEcoRenthouseBill
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoRenthouseBillOrderSyncModel(AlipayModel):
    bill_number: Optional[str] = None
    bills: Optional[List[AlipayEcoRenthouseBill]] = None
    trade_id: Optional[str] = None
