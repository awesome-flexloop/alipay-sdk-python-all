#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AmountWf import AmountWf
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainWfSettlementofexchangeQueryModel(AlipayModel):
    exchangeamount: Optional[AmountWf] = None
    requestid: Optional[str] = None
    scene: Optional[str] = None
    sellerid: Optional[str] = None
    site: Optional[str] = None
    siteuserid: Optional[str] = None
