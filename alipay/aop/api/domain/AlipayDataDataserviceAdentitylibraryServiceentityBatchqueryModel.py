#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdentitylibraryServiceentityBatchqueryModel(AlipayModel):
    current: Optional[str] = None
    goods_id: Optional[str] = None
    goods_name: Optional[str] = None
    market_target_code: Optional[str] = None
    page_size: Optional[str] = None
    principal_id: Optional[str] = None
    principal_tag: Optional[str] = None
    service_entity_app_id: Optional[str] = None
    service_entity_out_source: Optional[str] = None
    service_entity_type: Optional[str] = None
