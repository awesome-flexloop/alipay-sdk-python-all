#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalIndustrydataImCancelModel(AlipayModel):
    alipay_chat_id: Optional[str] = None
    alipay_msg_id: Optional[str] = None
    alipay_order_id: Optional[str] = None
    channel_code: Optional[str] = None
    merchant_user_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_chat_id: Optional[str] = None
    out_msg_id: Optional[str] = None
    recall_reason: Optional[str] = None
    scene_code: Optional[str] = None
