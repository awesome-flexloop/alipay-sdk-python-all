#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PaytoolCancelRequestDetail import PaytoolCancelRequestDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessOrderCancelModel(AlipayModel):
    cancel_paytool_list: Optional[List[PaytoolCancelRequestDetail]] = None
    merchant_order_no: Optional[str] = None
    order_no: Optional[str] = None
