#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemUpdateByIdParam import ItemUpdateByIdParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemByidModifyModel(AlipayModel):
    item_list: Optional[List[ItemUpdateByIdParam]] = None
    store_code: Optional[str] = None
