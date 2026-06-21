#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppMiniTemplatemessageSendModel(AlipayModel):
    data: Optional[str] = None
    form_id: Optional[str] = None
    page: Optional[str] = None
    to_open_id: Optional[str] = None
    to_user_id: Optional[str] = None
    user_template_id: Optional[str] = None
