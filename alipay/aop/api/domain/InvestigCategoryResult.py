#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.InvestigCategoryData import InvestigCategoryData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InvestigCategoryResult(AlipayModel):
    category: Optional[str] = None
    category_result: Optional[List[InvestigCategoryData]] = None
