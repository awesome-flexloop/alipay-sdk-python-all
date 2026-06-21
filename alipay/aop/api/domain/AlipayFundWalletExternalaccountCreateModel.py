#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletExternalaccountCreateModel(AlipayModel):
    biz_scene: Optional[str] = None
    external_account_type: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    product_code: Optional[str] = None
    template_id: Optional[str] = None
    user_id: Optional[str] = None
    user_wallet_id: Optional[str] = None
