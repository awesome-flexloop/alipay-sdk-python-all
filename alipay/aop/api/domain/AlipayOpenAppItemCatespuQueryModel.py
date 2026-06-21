#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KeyAttributeQueryRequest import KeyAttributeQueryRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppItemCatespuQueryModel(AlipayModel):
    category_id: Optional[str] = None
    key_attrs: Optional[List[KeyAttributeQueryRequest]] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
