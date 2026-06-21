#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FxiaokeCreateOrUpdateCustomerCloudPlatformRequest(AlipayModel):
    cid: Optional[str] = None
    crm_code: Optional[str] = None
    current_cloud_platform: Optional[str] = None
    current_cloud_platform_db: Optional[str] = None
    current_data_size: Optional[str] = None
    current_db_consumption: Optional[str] = None
    current_month_consumption_total: Optional[str] = None
    life_status: Optional[str] = None
