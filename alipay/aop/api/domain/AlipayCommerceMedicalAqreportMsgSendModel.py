#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalAqreportMsgSendModel(AlipayModel):
    biz_principal: Optional[str] = None
    department: Optional[str] = None
    hospital_name: Optional[str] = None
    msg_create_time: Optional[str] = None
    msg_modified_time: Optional[str] = None
    out_biz_no: Optional[str] = None
    report_name: Optional[str] = None
    report_num: Optional[str] = None
    report_time: Optional[str] = None
    source_name: Optional[str] = None
    template_code: Optional[str] = None
    uscc: Optional[str] = None
    user_card_no: Optional[str] = None
    user_card_type: Optional[str] = None
    user_phone_no: Optional[str] = None
