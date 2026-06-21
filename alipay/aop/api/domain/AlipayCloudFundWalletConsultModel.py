#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudFundWalletConsultModel(AlipayModel):
    biz_scene: Optional[str] = None
    identity: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    product_code: Optional[str] = None
    search_type: Optional[str] = None
    user_wallet_id: Optional[str] = None
