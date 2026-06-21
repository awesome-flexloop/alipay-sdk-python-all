#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SettlementBillCreateOrder import SettlementBillCreateOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncSettleSettlementbillCreateModel(AlipayModel):
    settlement_bill_create_order: Optional[List[SettlementBillCreateOrder]] = None
