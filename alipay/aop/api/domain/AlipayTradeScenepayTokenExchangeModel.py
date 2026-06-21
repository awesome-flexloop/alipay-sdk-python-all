#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ScenePayToken import ScenePayToken
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayTradeScenepayTokenExchangeModel(AlipayModel):
    biz_scene: Optional[str] = None
    product_code: Optional[str] = None
    scene_pay_token: Optional[ScenePayToken] = None
    seller_partner_id: Optional[str] = None
    seller_secondary_merchant_id: Optional[str] = None
    sub_biz_scene: Optional[str] = None
    tiny_app_id: Optional[str] = None
