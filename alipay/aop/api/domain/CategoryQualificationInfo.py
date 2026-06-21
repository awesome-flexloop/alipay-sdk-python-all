#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GroupPurchaseImageInfo import GroupPurchaseImageInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CategoryQualificationInfo(AlipayModel):
    images: Optional[List[GroupPurchaseImageInfo]] = None
    qual_code: Optional[str] = None
