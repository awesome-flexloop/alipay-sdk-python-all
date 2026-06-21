#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportEtcCardapplyNotifyModel(AlipayModel):
    biz_status: Optional[str] = None
    biz_time: Optional[str] = None
    desc: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
