#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessOrderQueryModel(AlipayModel):
    merchant_order_no: Optional[str] = None
    order_no: Optional[str] = None
    paytool_request_no: Optional[str] = None
