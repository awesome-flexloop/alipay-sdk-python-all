#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KmsBakingInventoryDTO(AlipayModel):
    accumulate_inventory: Optional[str] = None
    data_id: Optional[str] = None
    ending_inventory: Optional[str] = None
    ending_position: Optional[str] = None
    opening_inventory: Optional[str] = None
    operation_name: Optional[str] = None
    operation_num: Optional[str] = None
    operation_time: Optional[str] = None
    operator: Optional[str] = None
    sku_batch: Optional[str] = None
    sku_id: Optional[str] = None
    starting_position: Optional[str] = None
