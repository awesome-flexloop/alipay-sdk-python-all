#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RemindVO import RemindVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalEbbenefitDingmsgSendModel(AlipayModel):
    biz_type: Optional[str] = None
    data: Optional[RemindVO] = None
    eb_user_id: Optional[str] = None
    inquiry_mode: Optional[str] = None
    jump_url: Optional[str] = None
    msg_time: Optional[str] = None
    msg_type: Optional[str] = None
    order_id: Optional[str] = None
    order_type: Optional[str] = None
    out_order_id: Optional[str] = None
    out_parent_order_id: Optional[str] = None
    out_sub_user_id: Optional[str] = None
    out_user_id: Optional[str] = None
