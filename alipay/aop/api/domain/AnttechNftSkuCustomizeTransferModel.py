#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechNftSkuCustomizeTransferModel(AlipayModel):
    camp_id: Optional[str] = None
    fans_id: Optional[str] = None
    fans_id_type: Optional[str] = None
    sku_id: Optional[str] = None
    source_file_id: Optional[str] = None
    sticker_file_id: Optional[str] = None
    third_biz_no: Optional[str] = None
    thumbnail_file_id: Optional[str] = None
