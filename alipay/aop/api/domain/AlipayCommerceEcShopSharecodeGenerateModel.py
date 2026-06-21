#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcShopSharecodeGenerateModel(AlipayModel):
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    open_id: Optional[str] = None
    page_code: Optional[str] = None
    shop_id: Optional[str] = None
    standard_id: Optional[str] = None
    sub_scene: Optional[str] = None
    user_id: Optional[str] = None
