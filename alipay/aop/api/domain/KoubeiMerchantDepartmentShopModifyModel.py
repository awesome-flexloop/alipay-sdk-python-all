#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SimpleShopModel import SimpleShopModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMerchantDepartmentShopModifyModel(AlipayModel):
    auth_code: Optional[str] = None
    dept_id: Optional[str] = None
    dept_type: Optional[str] = None
    shop_list_to_add: Optional[List[SimpleShopModel]] = None
    shop_list_to_remove: Optional[List[SimpleShopModel]] = None
