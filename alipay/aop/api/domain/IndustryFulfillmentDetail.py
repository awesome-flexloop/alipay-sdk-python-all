#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class IndustryFulfillmentDetail(AlipayModel):
    fulfillment_amount: Optional[str] = None
    gmt_payment: Optional[str] = None
    out_request_no: Optional[str] = None
