#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ContentVo import ContentVo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataImSyncModel(AlipayModel):
    alipay_chat_id: Optional[str] = None
    alipay_order_id: Optional[str] = None
    channel_code: Optional[str] = None
    content: Optional[ContentVo] = None
    merchant_user_id: Optional[str] = None
    msg_time: Optional[str] = None
    msg_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_chat_id: Optional[str] = None
    out_doctor_id: Optional[str] = None
    out_msg_id: Optional[str] = None
    provider_type: Optional[str] = None
    scene_code: Optional[str] = None
    service_provider_name: Optional[str] = None
