#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KnCertSendOrderDetail(AlipayModel):
    cert_remain_point: Optional[str] = None
    cert_template_id: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_expire: Optional[str] = None
    send_order_id: Optional[str] = None
