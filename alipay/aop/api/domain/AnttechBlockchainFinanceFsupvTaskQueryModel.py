#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceFsupvTaskQueryModel(AlipayModel):
    fund_supv_product_code: Optional[str] = None
    supervised_id_number: Optional[str] = None
    supervisor_id_number: Optional[str] = None
