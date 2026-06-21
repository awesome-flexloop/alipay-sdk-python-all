#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ExtendStrategy import ExtendStrategy
from alipay.aop.api.domain.MerchantChargingRule import MerchantChargingRule
from alipay.aop.api.domain.WalletMarketingRule import WalletMarketingRule
from alipay.aop.api.domain.WithdrawExtend import WithdrawExtend
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletWithdrawModel(AlipayModel):
    amount: Optional[str] = None
    biz_scene: Optional[str] = None
    extend_strategy: Optional[ExtendStrategy] = None
    merchant_charging_rule: Optional[MerchantChargingRule] = None
    order_title: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    user_wallet_id: Optional[str] = None
    wallet_marketing_rule: Optional[WalletMarketingRule] = None
    withdraw_extend: Optional[WithdrawExtend] = None
