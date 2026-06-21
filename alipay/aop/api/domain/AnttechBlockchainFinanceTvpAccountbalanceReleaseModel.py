#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceTvpAccountbalanceReleaseModel(AlipayModel):
    account_no: Optional[str] = None
    amount: Optional[str] = None
    product_code: Optional[str] = None
    request_no: Optional[str] = None
