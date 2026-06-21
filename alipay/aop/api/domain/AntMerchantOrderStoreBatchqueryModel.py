#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantOrderStoreBatchqueryModel(AlipayModel):
    end_time: Optional[str] = None
    order_status: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    scene: Optional[str] = None
    shop_id: Optional[str] = None
    start_time: Optional[str] = None
    store_open_id: Optional[str] = None
