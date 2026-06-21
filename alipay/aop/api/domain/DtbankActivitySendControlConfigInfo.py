#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DtbankActivitySendControlConfigInfo(AlipayModel):
    api_send_control_content_list: Optional[str] = None
    api_send_control_type: Optional[str] = None
    play_name_list: Optional[str] = None
    public_domain: Optional[str] = None
    send_type: Optional[str] = None
