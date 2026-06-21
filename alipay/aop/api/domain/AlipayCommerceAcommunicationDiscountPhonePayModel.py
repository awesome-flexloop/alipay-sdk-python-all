#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAcommunicationDiscountPhonePayModel(AlipayModel):
    client_ip: Optional[str] = None
    face: Optional[str] = None
    item_id: Optional[str] = None
    item_tag: Optional[str] = None
    mobile: Optional[str] = None
    out_biz_no: Optional[str] = None
    price: Optional[str] = None
    scene: Optional[str] = None
    sub_source: Optional[str] = None
