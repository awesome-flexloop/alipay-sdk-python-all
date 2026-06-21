#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UserAssetInfoVO import UserAssetInfoVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class JointAccountBillDetailDTO(AlipayModel):
    account_id: Optional[str] = None
    amount: Optional[str] = None
    bill_no: Optional[str] = None
    biz_date: Optional[str] = None
    biz_no: Optional[str] = None
    in_out: Optional[str] = None
    open_id: Optional[str] = None
    out_trade_no: Optional[str] = None
    payer_asset_info: Optional[UserAssetInfoVO] = None
    seller_full_name: Optional[str] = None
    seller_logon_id: Optional[str] = None
    title: Optional[str] = None
    user_id: Optional[str] = None
