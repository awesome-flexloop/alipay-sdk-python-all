#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundZcardprodUserQueryModel(AlipayModel):
    account_id: Optional[str] = None
    biz_scene_code: Optional[str] = None
    business_params: Optional[str] = None
    out_card_no: Optional[str] = None
    product_code: Optional[str] = None
    user_id: Optional[str] = None
    user_open_id: Optional[str] = None
