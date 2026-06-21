#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemCodeUpdateByCodeVO import ItemCodeUpdateByCodeVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemcodeBycodeModifyModel(AlipayModel):
    item_code_data: Optional[List[ItemCodeUpdateByCodeVO]] = None
    store_code: Optional[str] = None
