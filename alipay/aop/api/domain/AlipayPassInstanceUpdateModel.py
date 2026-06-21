#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPassInstanceUpdateModel(AlipayModel):
    channel_id: Optional[str] = None
    open_id: Optional[str] = None
    serial_number: Optional[str] = None
    status: Optional[str] = None
    tpl_params: Optional[str] = None
    user_id: Optional[str] = None
    verify_code: Optional[str] = None
    verify_type: Optional[str] = None
