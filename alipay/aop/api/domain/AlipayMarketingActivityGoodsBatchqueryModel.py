#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingActivityGoodsBatchqueryModel(AlipayModel):
    activity_id: Optional[str] = None
    goods_use_type: Optional[str] = None
    merchant_access_mode: Optional[str] = None
    merchant_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    product_version: Optional[str] = None
