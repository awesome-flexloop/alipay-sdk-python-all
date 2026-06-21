#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoContractMessageSendModel(AlipayModel):
    batch_no: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    flow_id: Optional[str] = None
    isv_app_id: Optional[str] = None
    msg_template_id: Optional[str] = None
    open_ids: Optional[str] = None
    sign_platform_code: Optional[str] = None
    user_ids: Optional[str] = None
