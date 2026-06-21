#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseMcommentFootprintUploadModel(AlipayModel):
    biz_type: Optional[str] = None
    ext_data: Optional[str] = None
    footprint_model_code: Optional[str] = None
    footprint_model_data: Optional[str] = None
    footprint_time: Optional[str] = None
    item_id: Optional[str] = None
    open_id: Optional[str] = None
    source: Optional[str] = None
    user_id: Optional[str] = None
