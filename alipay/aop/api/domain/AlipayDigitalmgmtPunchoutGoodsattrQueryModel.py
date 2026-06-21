#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MallAttrValue import MallAttrValue
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtPunchoutGoodsattrQueryModel(AlipayModel):
    attr_value_list: Optional[List[MallAttrValue]] = None
    is_valid: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
