#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AxfItemCategoryQualificationReq import AxfItemCategoryQualificationReq
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLifeserviceCategorySignModel(AlipayModel):
    category_code: Optional[str] = None
    qualification_info: Optional[List[AxfItemCategoryQualificationReq]] = None
