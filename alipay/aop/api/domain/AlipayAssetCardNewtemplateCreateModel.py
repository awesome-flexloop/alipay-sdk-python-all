#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CardCreditInfo import CardCreditInfo
from alipay.aop.api.domain.CardFundInfo import CardFundInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayAssetCardNewtemplateCreateModel(AlipayModel):
    account_model: Optional[str] = None
    assets_code: Optional[str] = None
    biz_from: Optional[str] = None
    card_fund_infos: Optional[List[CardFundInfo]] = None
    card_model: Optional[str] = None
    card_name: Optional[str] = None
    creator: Optional[str] = None
    credit_info: Optional[CardCreditInfo] = None
    extend_info: Optional[str] = None
    operator: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    period_type: Optional[str] = None
    product_code: Optional[str] = None
    settle_user_id: Optional[str] = None
    sign_principal: Optional[str] = None
