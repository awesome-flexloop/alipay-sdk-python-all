#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemConsultInfo import ItemConsultInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ItemPromoInfo(AlipayModel):
    item_consult_list: Optional[List[ItemConsultInfo]] = None
    item_cover_pic: Optional[str] = None
    item_desc: Optional[str] = None
    item_detail_pic_list: Optional[str] = None
    item_name: Optional[str] = None
