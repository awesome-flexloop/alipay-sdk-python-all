#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudFundWalletDepositorderCreateModel(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    identity: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    time_expire: Optional[str] = None
    user_wallet_id: Optional[str] = None
