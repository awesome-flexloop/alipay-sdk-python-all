#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class VoucherSingleItemInfo(AlipayModel):
    item_cover_pic: Optional[str] = None
    item_desc: Optional[str] = None
    item_detail_pic_list: Optional[str] = None
    item_name: Optional[str] = None
    item_sku_id_list: Optional[str] = None
