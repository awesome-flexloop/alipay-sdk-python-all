#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcShoppoolShopGetModel(AlipayModel):
    enterprise_id: Optional[str] = None
    shop_group_id: Optional[str] = None
    shop_id_list: Optional[str] = None
