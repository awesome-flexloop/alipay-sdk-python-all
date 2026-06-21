#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMsgUnifiedSendModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    api_service: Optional[str] = None
    ext_info: Optional[str] = None
    ext_params: Optional[str] = None
    hospital_code: Optional[str] = None
    hospital_name: Optional[str] = None
    merchant_order_status: Optional[str] = None
    message_channel: Optional[str] = None
    order_create_time: Optional[str] = None
    order_modified_time: Optional[str] = None
    org_name: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    template_code: Optional[str] = None
    uscc: Optional[str] = None
    user_card_no: Optional[str] = None
    user_card_type: Optional[str] = None
