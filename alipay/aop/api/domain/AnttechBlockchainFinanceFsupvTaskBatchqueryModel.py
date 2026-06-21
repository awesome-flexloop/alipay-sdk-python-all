#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceFsupvTaskBatchqueryModel(AlipayModel):
    fund_supv_product_code: Optional[str] = None
    query_date: Optional[str] = None
    supervisor_id_number: Optional[str] = None
