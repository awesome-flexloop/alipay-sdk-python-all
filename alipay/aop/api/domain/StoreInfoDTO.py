#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StoreInfoDTO(AlipayModel):
    mall_id: Optional[str] = None
    real_store_id: Optional[str] = None
    real_store_id_list: Optional[str] = None
