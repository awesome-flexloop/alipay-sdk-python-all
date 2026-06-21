#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceElectricUserBatchqueryModel(AlipayModel):
    agreement_code: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
