#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudFundWalletDestroyModel(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    identity: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    user_wallet_id: Optional[str] = None
