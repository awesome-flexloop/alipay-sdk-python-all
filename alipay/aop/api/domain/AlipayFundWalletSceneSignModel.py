#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WalletMarketingRule import WalletMarketingRule
from alipay.aop.api.domain.WalletUserIdentityInfo import WalletUserIdentityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletSceneSignModel(AlipayModel):
    biz_scene: Optional[str] = None
    need_check_identity: Optional[str] = None
    out_biz_no: Optional[str] = None
    principal_open_id: Optional[str] = None
    product_code: Optional[str] = None
    user_id: Optional[str] = None
    wallet_marketing_rule: Optional[WalletMarketingRule] = None
    wallet_template_id: Optional[str] = None
    wallet_user_identity_info: Optional[WalletUserIdentityInfo] = None
