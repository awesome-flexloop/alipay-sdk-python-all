#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiCateringKmsBakingBatchqueryModel(AlipayModel):
    forecast_date: Optional[str] = None
    shop_id: Optional[str] = None
    sku_id: Optional[str] = None
