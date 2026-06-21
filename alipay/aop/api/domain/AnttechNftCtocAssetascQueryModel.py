#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftCtocAssetascQueryModel(AlipayModel):
    access_token: Optional[str] = None
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    last_index: Optional[str] = None
    last_index_str: Optional[str] = None
    sku_id_list: Optional[str] = None
    sku_id_list_str: Optional[str] = None
