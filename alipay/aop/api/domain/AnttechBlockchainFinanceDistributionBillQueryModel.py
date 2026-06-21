#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceDistributionBillQueryModel(AlipayModel):
    distribution_order_id: Optional[str] = None
    distribution_pro_no: Optional[str] = None
    write_off_biz_no: Optional[str] = None
