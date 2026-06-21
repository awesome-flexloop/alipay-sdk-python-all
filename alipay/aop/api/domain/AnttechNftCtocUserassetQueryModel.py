#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftCtocUserassetQueryModel(AlipayModel):
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    sku_id_list: Optional[str] = None
