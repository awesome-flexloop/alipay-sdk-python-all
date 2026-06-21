#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportVehicleownerCampaignModifyModel(AlipayModel):
    activity_icon: Optional[str] = None
    activity_id: Optional[str] = None
    activity_record: Optional[str] = None
    activity_url: Optional[str] = None
    biz_code: Optional[str] = None
    effective_end: Optional[str] = None
    effective_start: Optional[str] = None
    ext_info: Optional[str] = None
    last_platform: Optional[str] = None
    last_store_id: Optional[str] = None
    out_biz_id: Optional[str] = None
    priority_booth: Optional[str] = None
