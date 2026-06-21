#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetCardDepositModel(AlipayModel):
    amount: Optional[str] = None
    asset_amount: Optional[str] = None
    biz_dt: Optional[str] = None
    biz_no: Optional[str] = None
    extend_info: Optional[str] = None
    fund_scence: Optional[str] = None
    open_id: Optional[str] = None
    product_code: Optional[str] = None
    template_id: Optional[str] = None
    user_id: Optional[str] = None
