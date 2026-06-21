#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMerchantOrderDigestUnlimitedBatchqueryModel(AlipayModel):
    buyer_id: Optional[str] = None
    end_time: Optional[str] = None
    merchant_app_id: Optional[str] = None
    merchant_user_id: Optional[str] = None
    open_id: Optional[str] = None
    order_source: Optional[str] = None
    size: Optional[str] = None
    start_time: Optional[str] = None
