#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExternalItemOperationRecordQueryDTO(AlipayModel):
    ant_ser_prod_no: Optional[str] = None
    biz_data: Optional[str] = None
    finish_time: Optional[str] = None
    init_time: Optional[str] = None
    merchant_item_code: Optional[str] = None
    record_id: Optional[str] = None
    refresh_type: Optional[str] = None
    status: Optional[str] = None
