#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMessageSendModel(AlipayModel):
    out_biz_no: Optional[str] = None
    phone_number: Optional[str] = None
    sms_up_extend_code: Optional[str] = None
    template_code: Optional[str] = None
    template_param: Optional[str] = None
    template_param_json: Optional[str] = None
