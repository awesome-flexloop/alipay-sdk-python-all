#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletCardQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    biz_type: Optional[str] = None
    card_no: Optional[str] = None
    current_page: Optional[str] = None
    page_size: Optional[str] = None
    principal_id: Optional[str] = None
    principal_type: Optional[str] = None
    product_code: Optional[str] = None
