#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudFundTradePayModel(AlipayModel):
    agreement_no: Optional[str] = None
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    external_agreement_no: Optional[str] = None
    identity: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    merchant_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    product_code: Optional[str] = None
    subject: Optional[str] = None
    user_wallet_id: Optional[str] = None
