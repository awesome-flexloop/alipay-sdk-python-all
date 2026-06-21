#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalFincloudFinsaasTenantchannelListBatchqueryModel(AlipayModel):
    channel_category: Optional[str] = None
    status: Optional[str] = None
    tenant_code: Optional[str] = None
