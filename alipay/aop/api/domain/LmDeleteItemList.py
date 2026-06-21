#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LmDeleteItemList(AlipayModel):
    gmt_modified: Optional[str] = None
    item_id: Optional[str] = None
    lm_item_id: Optional[str] = None
    sku_id_list: Optional[str] = None
