#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalNoSubscribeOrderMsgInfo import MedicalNoSubscribeOrderMsgInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalNosubscribeOrdermsgSendModel(AlipayModel):
    alipay_open_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    ext_info: Optional[MedicalNoSubscribeOrderMsgInfo] = None
    merchant_order_status: Optional[str] = None
    order_create_time: Optional[str] = None
    order_modified_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    template_code: Optional[str] = None
    user_card_no: Optional[str] = None
    user_card_type: Optional[str] = None
