#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpCreditlinkloanDataSaveModel(AlipayModel):
    collect_data_content: Optional[str] = None
    collect_data_type: Optional[str] = None
    merchant_biz_no: Optional[str] = None
    order_type: Optional[str] = None
