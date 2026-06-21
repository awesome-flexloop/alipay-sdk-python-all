#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WalletTransferInfo import WalletTransferInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletTransferCreateModel(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    open_id: Optional[str] = None
    operate_type: Optional[str] = None
    operate_user_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    payee_fund_detail: Optional[WalletTransferInfo] = None
    payer_fund_detail: Optional[WalletTransferInfo] = None
    product_code: Optional[str] = None
