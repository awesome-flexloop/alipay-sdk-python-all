#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditEpRebusinessentityStoreQueryModel(AlipayModel):
    platform_id: Optional[str] = None
    platform_id_list: Optional[str] = None
    platform_type_list: Optional[str] = None
    product_code: Optional[str] = None
    rel_type_code_list: Optional[str] = None
    store_id: Optional[str] = None
