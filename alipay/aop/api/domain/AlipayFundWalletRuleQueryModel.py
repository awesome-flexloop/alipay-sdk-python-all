#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundWalletRuleQueryModel(AlipayModel):
    biz_scene: Optional[str] = None
    entity_condition: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    product_code: Optional[str] = None
    wallet_template_id: Optional[str] = None
