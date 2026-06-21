#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpLabelPlateinfoNotifyModel(AlipayModel):
    channel: Optional[str] = None
    commission: Optional[str] = None
    created_at: Optional[str] = None
    delivered_at: Optional[str] = None
    delivered_signed_at: Optional[str] = None
    granted_at: Optional[str] = None
    inner_biz_no: Optional[str] = None
    order_extends: Optional[str] = None
    pay_amount: Optional[str] = None
    pay_at: Optional[str] = None
    postage_amount: Optional[str] = None
    product_amount: Optional[str] = None
    refund_amount: Optional[str] = None
    refund_at: Optional[str] = None
    status: Optional[str] = None
    trigger_event_flag: Optional[str] = None
    trigger_order_sn: Optional[str] = None
