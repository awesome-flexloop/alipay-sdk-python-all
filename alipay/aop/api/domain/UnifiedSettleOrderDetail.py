#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UnifiedSettleOrderDetail(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    external_inst_biz_date: Optional[str] = None
    external_inst_create_date: Optional[str] = None
    gmt_create: Optional[str] = None
    inst_order_id: Optional[str] = None
    order_id: Optional[str] = None
    order_sync_id: Optional[str] = None
    out_request_no: Optional[str] = None
    out_trade_no: Optional[str] = None
    request_type: Optional[str] = None
    status: Optional[str] = None
