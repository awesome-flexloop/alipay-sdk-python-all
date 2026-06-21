#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpInteopAppauthCreateModel(AlipayModel):
    inteop_order_no: Optional[str] = None
    isv_app_id: Optional[str] = None
    out_biz_no: Optional[str] = None
