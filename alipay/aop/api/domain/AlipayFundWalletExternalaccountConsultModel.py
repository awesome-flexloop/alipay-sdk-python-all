#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletExternalaccountConsultModel(AlipayModel):
    biz_scene: Optional[str] = None
    current_page: Optional[str] = None
    external_account_type: Optional[str] = None
    open_id: Optional[str] = None
    page_size: Optional[str] = None
    product_code: Optional[str] = None
    status: Optional[str] = None
    user_id: Optional[str] = None
    user_wallet_id: Optional[str] = None
