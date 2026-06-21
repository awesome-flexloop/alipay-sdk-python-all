#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustrySalaryAccountCreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    ext_info: Optional[str] = None
    merchant_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    out_user_id: Optional[str] = None
    parent_id: Optional[str] = None
    parent_type: Optional[str] = None
    product_code: Optional[str] = None
    scene: Optional[str] = None
    sign_xml: Optional[str] = None
