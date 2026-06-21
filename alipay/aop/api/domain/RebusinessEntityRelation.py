#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CompanyRelationInfo import CompanyRelationInfo
from alipay.aop.api.domain.ShopRelationInfo import ShopRelationInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RebusinessEntityRelation(AlipayModel):
    org_list: Optional[List[CompanyRelationInfo]] = None
    shop_list: Optional[List[ShopRelationInfo]] = None
