#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppLocalitemListQueryModel(AlipayModel):
    a_store_id: Optional[str] = None
    item_id_list: Optional[str] = None
    out_item_id_list: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    spu_status: Optional[str] = None
