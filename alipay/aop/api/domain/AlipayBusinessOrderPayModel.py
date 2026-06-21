#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PaytoolRequestDetail import PaytoolRequestDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessOrderPayModel(AlipayModel):
    order_no: Optional[str] = None
    paytool_list: Optional[List[PaytoolRequestDetail]] = None
