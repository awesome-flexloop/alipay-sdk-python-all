#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CreditPayMoneyVO import CreditPayMoneyVO
from alipay.aop.api.domain.CreditPayUserVO import CreditPayUserVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoantradePayAssetConsultModel(AlipayModel):
    alipay_partner_id: Optional[str] = None
    apply_amt: Optional[CreditPayMoneyVO] = None
    biz_scene: Optional[str] = None
    credit_asset_types: Optional[str] = None
    mybk_auth_scene_code: Optional[str] = None
    mybk_auth_token: Optional[str] = None
    order_infos: Optional[str] = None
    payment_sale_pd_code: Optional[str] = None
    platform_type: Optional[str] = None
    sub_biz_scene: Optional[str] = None
    sub_platform_type: Optional[str] = None
    user: Optional[CreditPayUserVO] = None
