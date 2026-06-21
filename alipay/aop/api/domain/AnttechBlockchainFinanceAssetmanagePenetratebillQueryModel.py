#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceAssetmanagePenetratebillQueryModel(AlipayModel):
    agreement_code: Optional[str] = None
    bill_date: Optional[str] = None
    bill_period: Optional[str] = None
