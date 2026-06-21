#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemCreateInfoParam import ItemCreateInfoParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemCreateModel(AlipayModel):
    item_list: Optional[List[ItemCreateInfoParam]] = None
    store_code: Optional[str] = None
