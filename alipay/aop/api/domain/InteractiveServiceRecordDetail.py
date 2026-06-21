#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InteractiveServiceRecordDetail(AlipayModel):
    batch_biz_id: Optional[str] = None
    biz_id: Optional[str] = None
    commodity_id: Optional[str] = None
    commodity_scene: Optional[str] = None
    content_code: Optional[str] = None
    dialogue: Optional[str] = None
    download_url: Optional[str] = None
    end_time: Optional[str] = None
    interact_duration: Optional[str] = None
    interact_result: Optional[str] = None
    open_id: Optional[str] = None
    phone_number: Optional[str] = None
    product_code: Optional[str] = None
    risk_labels: Optional[str] = None
    risk_types: Optional[str] = None
    start_time: Optional[str] = None
    total_round: Optional[str] = None
    user_id: Optional[str] = None
