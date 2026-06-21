#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainFinanceFsupvTaskCancelModel(AlipayModel):
    fund_supv_product_code: Optional[str] = None
    fund_supv_task_id: Optional[str] = None
    supervisor_id_number: Optional[str] = None
