#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CategoryQualificationInfo import CategoryQualificationInfo
from alipay.aop.api.domain.GroupPurchaseCategoryInfo import GroupPurchaseCategoryInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CategoryQualificationCombineInfo(AlipayModel):
    qualification_list: Optional[List[CategoryQualificationInfo]] = None
    rel_category_list: Optional[List[GroupPurchaseCategoryInfo]] = None
