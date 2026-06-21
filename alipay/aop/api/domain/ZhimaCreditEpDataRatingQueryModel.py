#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpDataRatingQueryModel(AlipayModel):
    biz_ext_param: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    ep_cert_no: Optional[str] = None
    ep_cert_type: Optional[str] = None
    ep_name: Optional[str] = None
    product_code: Optional[str] = None
    transaction_id: Optional[str] = None
