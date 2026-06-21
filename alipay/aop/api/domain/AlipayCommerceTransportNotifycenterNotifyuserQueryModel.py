#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceTransportNotifycenterNotifyuserQueryModel(AlipayModel):
    notify_id: Optional[str] = None
    notify_object: Optional[str] = None
    notify_object_open_id: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
