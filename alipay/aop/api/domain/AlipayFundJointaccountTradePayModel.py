#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountTradePayModel(AlipayModel):
    account_id: Optional[str] = None
    biz_scene: Optional[str] = None
    ext_info: Optional[str] = None
    hide_menu: Optional[str] = None
    product_code: Optional[str] = None
    type: Optional[str] = None
