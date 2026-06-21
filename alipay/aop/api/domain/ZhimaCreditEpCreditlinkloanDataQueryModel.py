#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCreditlinkloanDataQueryModel(AlipayModel):
    collect_data_type: Optional[str] = None
    merchant_biz_no: Optional[str] = None
    order_type: Optional[str] = None
