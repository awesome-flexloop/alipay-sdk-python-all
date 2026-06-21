#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderLocalsellBatchqueryModel(AlipayModel):
    create_end_time: Optional[str] = None
    create_start_time: Optional[str] = None
    item_type: Optional[str] = None
    merchant_order_no: Optional[str] = None
    mini_app_id: Optional[str] = None
    order_id: Optional[str] = None
    order_status: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    trade_no: Optional[str] = None
