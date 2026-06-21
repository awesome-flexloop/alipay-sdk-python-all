#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemAttrVO import AppItemAttrVO
from alipay.aop.api.domain.GuideInfoVO import GuideInfoVO
from alipay.aop.api.domain.LocalItemDirectModifySku import LocalItemDirectModifySku
from alipay.aop.api.domain.TimeRangeStructVO import TimeRangeStructVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppLocalitemDirectModifyModel(AlipayModel):
    a_store_id: Optional[str] = None
    attrs: Optional[List[AppItemAttrVO]] = None
    guide_info: Optional[List[GuideInfoVO]] = None
    item_id: Optional[str] = None
    out_item_id: Optional[str] = None
    sale_status: Optional[str] = None
    skus: Optional[List[LocalItemDirectModifySku]] = None
    sold_time: Optional[TimeRangeStructVO] = None
