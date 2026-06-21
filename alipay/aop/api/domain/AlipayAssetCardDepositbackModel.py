#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetCardDepositbackModel(AlipayModel):
    biz_dt: Optional[str] = None
    biz_no: Optional[str] = None
    depositback_amount: Optional[str] = None
    extend_info: Optional[str] = None
    fund_scene: Optional[str] = None
    open_id: Optional[str] = None
    original_bill_no: Optional[str] = None
    product_code: Optional[str] = None
    template_id: Optional[str] = None
    user_id: Optional[str] = None
