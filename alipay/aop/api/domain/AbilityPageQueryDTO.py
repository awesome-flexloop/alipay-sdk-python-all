#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SearchAbilityOrderData import SearchAbilityOrderData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AbilityPageQueryDTO(AlipayModel):
    page_data: Optional[List[SearchAbilityOrderData]] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    total_number: Optional[str] = None
