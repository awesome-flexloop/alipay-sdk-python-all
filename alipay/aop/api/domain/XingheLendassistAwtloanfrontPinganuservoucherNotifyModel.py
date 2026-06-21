#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistAwtloanfrontPinganuservoucherNotifyModel(AlipayModel):
    coupon_bind_time: Optional[str] = None
    coupon_expire_time: Optional[str] = None
    coupon_id: Optional[str] = None
    coupon_receive_time: Optional[str] = None
    coupon_status: Optional[str] = None
    coupon_template_id: Optional[str] = None
    notify_type: Optional[str] = None
    order_no: Optional[str] = None
    request_id: Optional[str] = None
    submit_time: Optional[str] = None
