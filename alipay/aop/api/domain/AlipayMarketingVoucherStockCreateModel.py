#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingVoucherStockCreateModel(AlipayModel):
    entity_list: Optional[str] = None
    out_biz_no: Optional[str] = None
    stock_id: Optional[str] = None
