#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DynamicAttributeVO import DynamicAttributeVO
from alipay.aop.api.domain.ItemDynamicQueryOrder import ItemDynamicQueryOrder
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DynamicDataVO(AlipayModel):
    attribute_list: Optional[List[DynamicAttributeVO]] = None
    order: Optional[ItemDynamicQueryOrder] = None
