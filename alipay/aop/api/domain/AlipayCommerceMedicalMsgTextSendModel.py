#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalMsgTextSendModel(AlipayModel):
    alipay_user_id: Optional[str] = None
    biz_principal: Optional[str] = None
    msg_content: Optional[str] = None
    msg_create_time: Optional[str] = None
    msg_modified_time: Optional[str] = None
    open_id: Optional[str] = None
    org_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    phone_no: Optional[str] = None
    template_id: Optional[str] = None
