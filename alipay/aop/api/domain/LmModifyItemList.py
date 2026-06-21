#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.LmModifySkuList import LmModifySkuList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LmModifyItemList(AlipayModel):
    can_sell: Optional[str] = None
    ext_json: Optional[str] = None
    gmt_modified: Optional[str] = None
    item_id: Optional[str] = None
    lm_item_id: Optional[str] = None
    sku_list: Optional[List[LmModifySkuList]] = None
