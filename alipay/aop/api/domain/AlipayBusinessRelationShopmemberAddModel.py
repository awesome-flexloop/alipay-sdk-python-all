#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.BusinessRelationShopMemberAddOption import BusinessRelationShopMemberAddOption
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBusinessRelationShopmemberAddModel(AlipayModel):
    add_option: Optional[BusinessRelationShopMemberAddOption] = None
    group_id: Optional[str] = None
    group_sub_type: Optional[str] = None
    group_type: Optional[str] = None
    real_shop_id: Optional[str] = None
    real_shop_no: Optional[str] = None
