#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundZcardprodUserUnbindModel(AlipayModel):
    account_id: Optional[str] = None
    asset_id: Optional[str] = None
    biz_scene_code: Optional[str] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    out_card_no: Optional[str] = None
    product_code: Optional[str] = None
    real_name: Optional[str] = None
