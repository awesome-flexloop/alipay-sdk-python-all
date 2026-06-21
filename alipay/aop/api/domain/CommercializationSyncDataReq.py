#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommercializationSyncDataReq(AlipayModel):
    data_link: Optional[str] = None
    data_sync_type: Optional[str] = None
    file_id: Optional[str] = None
    request_id: Optional[str] = None
    sync_timestamp: Optional[str] = None
