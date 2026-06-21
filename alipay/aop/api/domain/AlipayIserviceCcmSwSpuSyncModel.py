#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SpuAttribute import SpuAttribute
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmSwSpuSyncModel(AlipayModel):
    attribute: Optional[List[SpuAttribute]] = None
    brand: Optional[str] = None
    category: Optional[str] = None
    description: Optional[str] = None
    icon: Optional[str] = None
    is_delete: Optional[str] = None
    library_id: Optional[str] = None
    library_name: Optional[str] = None
    link_url: Optional[str] = None
    original_price: Optional[str] = None
    price: Optional[str] = None
    spu_id: Optional[str] = None
    status: Optional[str] = None
    title: Optional[str] = None
