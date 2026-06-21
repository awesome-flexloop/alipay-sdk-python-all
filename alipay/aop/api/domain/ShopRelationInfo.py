#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopRelationInfo(AlipayModel):
    credit_code: Optional[str] = None
    ent_id: Optional[str] = None
    ent_name: Optional[str] = None
    platform_id: Optional[str] = None
    platform_name: Optional[str] = None
    platform_type_code: Optional[str] = None
    reg_no: Optional[str] = None
    rel_type_code: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    shop_status: Optional[str] = None
    shop_type: Optional[str] = None
