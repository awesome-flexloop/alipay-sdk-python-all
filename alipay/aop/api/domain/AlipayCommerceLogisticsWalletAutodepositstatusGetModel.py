#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsWalletAutodepositstatusGetModel(AlipayModel):
    biz_product_code: Optional[str] = None
    biz_scene_code: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
    user_wallet_id: Optional[str] = None
    wallet_partner_id: Optional[str] = None
    wallet_template_id: Optional[str] = None
