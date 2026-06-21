#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandProductionOrderSyncModel(AlipayModel):
    amount: Optional[str] = None
    batch_no: Optional[str] = None
    item_id: Optional[str] = None
    project_no: Optional[str] = None
    regional_warehouse: Optional[str] = None
    value: Optional[str] = None
