#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportAuthBindingGetModel(AlipayModel):
    alipay_cert_type: Optional[str] = None
    biz_cert_type: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    channel: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    scene: Optional[str] = None
    user_id: Optional[str] = None
