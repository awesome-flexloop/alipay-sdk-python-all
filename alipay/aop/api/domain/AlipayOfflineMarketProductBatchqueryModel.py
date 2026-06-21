#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineMarketProductBatchqueryModel(AlipayModel):
    op_role: Optional[str] = None
    page_no: Optional[str] = None
    shop_id: Optional[str] = None
