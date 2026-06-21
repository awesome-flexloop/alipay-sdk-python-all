#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCreditlinkDataSubmitModel(AlipayModel):
    collect_id: Optional[str] = None
    consumer_merchant_no: Optional[str] = None
    data_content: Optional[str] = None
    data_type: Optional[str] = None
    merchant_request_id: Optional[str] = None
    product_code: Optional[str] = None
    serial_no: Optional[str] = None
