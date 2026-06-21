#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemIdStatusInfo import ItemIdStatusInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemstatusByidModifyModel(AlipayModel):
    item_info_list: Optional[List[ItemIdStatusInfo]] = None
    store_code: Optional[str] = None
