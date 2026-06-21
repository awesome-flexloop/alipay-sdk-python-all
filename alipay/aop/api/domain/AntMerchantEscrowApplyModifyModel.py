#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EscrowSettleCardInfo import EscrowSettleCardInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantEscrowApplyModifyModel(AlipayModel):
    ant_merchant_order_no: Optional[str] = None
    card_info: Optional[EscrowSettleCardInfo] = None
    out_request_no: Optional[str] = None
    platform_partner_id: Optional[str] = None
    seller_user_id: Optional[str] = None
