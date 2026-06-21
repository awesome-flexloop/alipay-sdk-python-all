#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationOrderNotifyModel(AlipayModel):
    alipay_order_no: Optional[str] = None
    channel: Optional[str] = None
    code: Optional[str] = None
    msg: Optional[str] = None
    out_order_no: Optional[str] = None
    out_order_status: Optional[str] = None
