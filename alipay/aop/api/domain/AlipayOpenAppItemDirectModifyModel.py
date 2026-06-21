#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemAttrVO import AppItemAttrVO
from alipay.aop.api.domain.GuideInfoVO import GuideInfoVO
from alipay.aop.api.domain.ItemDirectModifySku import ItemDirectModifySku
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppItemDirectModifyModel(AlipayModel):
    attrs: Optional[List[AppItemAttrVO]] = None
    guide_info: Optional[List[GuideInfoVO]] = None
    item_id: Optional[str] = None
    original_price: Optional[str] = None
    out_item_id: Optional[str] = None
    sale_price: Optional[str] = None
    sale_status: Optional[str] = None
    skus: Optional[List[ItemDirectModifySku]] = None
    stock_num: Optional[str] = None
