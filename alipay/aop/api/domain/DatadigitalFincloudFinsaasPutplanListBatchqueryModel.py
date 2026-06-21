#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasPutplanListBatchqueryModel(AlipayModel):
    channel_category: Optional[str] = None
    name: Optional[str] = None
    page: Optional[str] = None
    size: Optional[str] = None
    status: Optional[str] = None
    tenant_code: Optional[str] = None
    user_id: Optional[str] = None
