#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniOrderItembillBatchqueryModel(AlipayModel):
    create_time: Optional[str] = None
    mini_app_id: Optional[str] = None
    order_status: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    service_type_list: Optional[str] = None
    settle_status: Optional[str] = None
    settlement_date: Optional[str] = None
    trade_no: Optional[str] = None
