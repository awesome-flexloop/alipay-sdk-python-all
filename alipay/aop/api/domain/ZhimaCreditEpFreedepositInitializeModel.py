#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpFreedepositInitializeModel(AlipayModel):
    biz_channel: Optional[str] = None
    biz_source: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    credit_category: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_cert_type: Optional[str] = None
    ep_name: Optional[str] = None
    goto_url: Optional[str] = None
    member_type: Optional[str] = None
    merchant_order_no: Optional[str] = None
    name: Optional[str] = None
    out_request_no: Optional[str] = None
    product_code: Optional[str] = None
    request_id: Optional[str] = None
