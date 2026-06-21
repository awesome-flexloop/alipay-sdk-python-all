#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemCodeUpdateByIdVO import ItemCodeUpdateByIdVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemcodeByidModifyModel(AlipayModel):
    item_code_data: Optional[List[ItemCodeUpdateByIdVO]] = None
    store_code: Optional[str] = None
