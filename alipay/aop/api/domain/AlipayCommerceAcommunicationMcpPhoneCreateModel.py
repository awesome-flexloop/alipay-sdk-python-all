#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationMcpPhoneCreateModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    face: Optional[str] = None
    final_price: Optional[str] = None
    item_id: Optional[str] = None
    mobile: Optional[str] = None
    mobile_name: Optional[str] = None
    open_id: Optional[str] = None
    price: Optional[str] = None
    scene: Optional[str] = None
    sms_code: Optional[str] = None
    source: Optional[str] = None
    sub_source: Optional[str] = None
