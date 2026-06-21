#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleMerchantAssetRecordDTO(AlipayModel):
    amount: Optional[str] = None
    asset_type: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
    order_id: Optional[str] = None
    record_id: Optional[str] = None
    record_status: Optional[str] = None
    record_type: Optional[str] = None
