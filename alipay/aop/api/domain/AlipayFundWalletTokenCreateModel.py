#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.WalletUserIdentityInfo import WalletUserIdentityInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletTokenCreateModel(AlipayModel):
    agreement_pay_sign: Optional[str] = None
    back_url: Optional[str] = None
    back_url_type: Optional[str] = None
    biz_scene: Optional[str] = None
    business_params: Optional[str] = None
    identity: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    need_check_identity: Optional[str] = None
    need_guide_auto_deposit: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    real_name: Optional[str] = None
    skip_result: Optional[str] = None
    skip_result_when_wallet_opened: Optional[str] = None
    wallet_template_id: Optional[str] = None
    wallet_user_identity_info: Optional[WalletUserIdentityInfo] = None
