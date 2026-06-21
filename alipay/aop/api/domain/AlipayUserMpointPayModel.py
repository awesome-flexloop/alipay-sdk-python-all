#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DeductOrderDetail import DeductOrderDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserMpointPayModel(AlipayModel):
    biz_sub_type: Optional[str] = None
    biz_type: Optional[str] = None
    deduct_order_detail: Optional[DeductOrderDetail] = None
    out_biz_no: Optional[str] = None
    point: Optional[str] = None
