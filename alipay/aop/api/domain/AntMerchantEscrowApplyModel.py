#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EscrowBusinessInfo import EscrowBusinessInfo
from alipay.aop.api.domain.EscrowContactInfo import EscrowContactInfo
from alipay.aop.api.domain.EscrowLicense import EscrowLicense
from alipay.aop.api.domain.EscrowSettleCardInfo import EscrowSettleCardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantEscrowApplyModel(AlipayModel):
    business_info: Optional[EscrowBusinessInfo] = None
    card_info: Optional[EscrowSettleCardInfo] = None
    contact_info: Optional[EscrowContactInfo] = None
    license: Optional[EscrowLicense] = None
    out_request_no: Optional[str] = None
    platform_partner_id: Optional[str] = None
    seller_shop_name: Optional[str] = None
    seller_type: Optional[str] = None
    seller_user_id: Optional[str] = None
    seller_user_name: Optional[str] = None
