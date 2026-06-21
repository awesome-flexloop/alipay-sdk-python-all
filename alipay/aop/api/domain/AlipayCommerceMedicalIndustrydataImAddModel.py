#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ServiceProvider import ServiceProvider
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataImAddModel(AlipayModel):
    alipay_order_id: Optional[str] = None
    channel_code: Optional[str] = None
    merchant_user_id: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_chat_id: Optional[str] = None
    scene_code: Optional[str] = None
    service_providers: Optional[List[ServiceProvider]] = None
    user_id: Optional[str] = None
