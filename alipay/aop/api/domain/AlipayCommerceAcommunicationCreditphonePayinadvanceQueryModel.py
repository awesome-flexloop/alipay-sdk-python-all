#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationCreditphonePayinadvanceQueryModel(AlipayModel):
    alipay_biz_no: Optional[str] = None
    alipay_open_id: Optional[str] = None
    alipay_order_no: Optional[str] = None
    alipay_user_id: Optional[str] = None
    out_biz_no: Optional[str] = None
