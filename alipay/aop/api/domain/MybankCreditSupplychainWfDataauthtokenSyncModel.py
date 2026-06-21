#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSupplychainWfDataauthtokenSyncModel(AlipayModel):
    change_date: Optional[str] = None
    collection_status: Optional[str] = None
    data_collection_info_ids: Optional[str] = None
    platform_type: Optional[str] = None
    requestid: Optional[str] = None
    sellerid: Optional[str] = None
    site: Optional[str] = None
    siteuserid: Optional[str] = None
    stopped_reason: Optional[str] = None
