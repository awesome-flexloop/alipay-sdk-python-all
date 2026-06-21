#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AxfItemCategoryQualificationVO import AxfItemCategoryQualificationVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AxfItemCategoryVO(AlipayModel):
    category_code: Optional[str] = None
    category_name: Optional[str] = None
    category_status: Optional[str] = None
    parent_category_code: Optional[str] = None
    required_qualifications: Optional[AxfItemCategoryQualificationVO] = None
