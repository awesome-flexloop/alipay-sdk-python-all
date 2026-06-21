#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftAssetbyskuidQueryModel(AlipayModel):
    id_no: Optional[str] = None
    id_type: Optional[str] = None
    open_id: Optional[str] = None
    page: Optional[str] = None
    page_size: Optional[str] = None
    product_instance_id: Optional[str] = None
    req_msg_id: Optional[str] = None
    sku_id: Optional[str] = None
