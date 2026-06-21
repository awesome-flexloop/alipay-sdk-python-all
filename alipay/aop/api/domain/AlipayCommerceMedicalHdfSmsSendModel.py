#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalHdfSmsSendModel(AlipayModel):
    sms_app_id: Optional[str] = None
    template_args_str: Optional[str] = None
    template_id: Optional[str] = None
    third_msg_id: Optional[str] = None
    to_account_no: Optional[str] = None
