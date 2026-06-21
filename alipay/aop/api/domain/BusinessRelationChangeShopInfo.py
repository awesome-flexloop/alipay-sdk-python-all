#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BusinessRelationChangeMemberInfo import BusinessRelationChangeMemberInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BusinessRelationChangeShopInfo(AlipayModel):
    change_member_infos: Optional[List[BusinessRelationChangeMemberInfo]] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    process_status: Optional[str] = None
    real_shop_id: Optional[str] = None
    real_shop_no: Optional[str] = None
    shop_name: Optional[str] = None
