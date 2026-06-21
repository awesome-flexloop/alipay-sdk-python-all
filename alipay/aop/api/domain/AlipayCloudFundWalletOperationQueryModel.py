#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudFundWalletOperationQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    biz_types: Optional[str] = None
    current_page: Optional[str] = None
    end_biz_dt: Optional[str] = None
    identity: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    page_size: Optional[str] = None
    product_code: Optional[str] = None
    start_biz_dt: Optional[str] = None
    user_wallet_id: Optional[str] = None
