#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsQueryPerson(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    channel_user_id: Optional[str] = None
    channel_user_source: Optional[str] = None
    type: Optional[str] = None
