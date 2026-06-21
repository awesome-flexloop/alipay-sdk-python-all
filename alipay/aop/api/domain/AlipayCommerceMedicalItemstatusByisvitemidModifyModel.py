#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemStatusUpdateByIsvItemIdParam import ItemStatusUpdateByIsvItemIdParam
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalItemstatusByisvitemidModifyModel(AlipayModel):
    isv_store_code: Optional[str] = None
    item_status_list: Optional[List[ItemStatusUpdateByIsvItemIdParam]] = None
