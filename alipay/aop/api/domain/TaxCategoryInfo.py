#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RateInfo import RateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaxCategoryInfo(AlipayModel):
    collection_rate: Optional[List[RateInfo]] = None
    description: Optional[str] = None
    item_category_name: Optional[str] = None
    item_name: Optional[str] = None
    parent_code: Optional[str] = None
    specific_element_tag: Optional[str] = None
    tax_code: Optional[str] = None
    vat_rate: Optional[List[RateInfo]] = None
