#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftSkuCastSubmitModel(AlipayModel):
    apply_no: Optional[str] = None
    author: Optional[str] = None
    creation_time: Optional[str] = None
    custom_flag: Optional[str] = None
    issuer: Optional[str] = None
    quantity: Optional[str] = None
    sku_ac_color: Optional[str] = None
    sku_class: Optional[str] = None
    sku_introduction: Optional[str] = None
    sku_name: Optional[str] = None
    sku_type: Optional[str] = None
    source_file_model_id: Optional[str] = None
    sub_sku_class: Optional[str] = None
    thumbnail_model_id: Optional[str] = None
    unlimited_ac_code: Optional[str] = None
