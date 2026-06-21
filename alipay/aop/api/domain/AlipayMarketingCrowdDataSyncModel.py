#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCrowdDataSyncModel(AlipayModel):
    biz_from: Optional[str] = None
    create_id: Optional[str] = None
    crowd_id: Optional[str] = None
    crowd_name: Optional[str] = None
    crowd_size: Optional[str] = None
    crowd_status: Optional[str] = None
    end_time: Optional[str] = None
    owner_id: Optional[str] = None
    start_time: Optional[str] = None
    update_circle_type: Optional[str] = None
