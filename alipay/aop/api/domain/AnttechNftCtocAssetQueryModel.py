#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftCtocAssetQueryModel(AlipayModel):
    access_token: Optional[str] = None
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    last_index: Optional[str] = None
    sku_id_list: Optional[str] = None
