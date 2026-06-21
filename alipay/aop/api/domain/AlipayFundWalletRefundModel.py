#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RefundBusinessExtend import RefundBusinessExtend
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletRefundModel(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    original_deposit_order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    principal_id: Optional[str] = None
    principal_open_id: Optional[str] = None
    principal_type: Optional[str] = None
    product_code: Optional[str] = None
    refund_business_extend: Optional[RefundBusinessExtend] = None
    refund_strategy: Optional[str] = None
    user_wallet_id: Optional[str] = None
